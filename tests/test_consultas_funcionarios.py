"""Testes automatizados para validar o schema, a carga e as consultas SQL."""

from pathlib import Path
import re
import sqlite3
import unittest

BASE_DIR = Path(__file__).resolve().parent.parent
SQL_DIR = BASE_DIR / "sql"


def _adaptar_mysql_para_sqlite(sql_text: str) -> str:
    """Converte diretivas exclusivas de MySQL para execução em SQLite em memória."""
    # Remove comentários de linha antes de filtrar diretivas de banco
    linhas = [
        linha
        for linha in sql_text.splitlines()
        if not linha.strip().startswith("--")
    ]
    texto = "\n".join(linhas)
    texto = re.sub(
        r"CREATE\s+DATABASE\b.*?;",
        "",
        texto,
        flags=re.IGNORECASE | re.DOTALL,
    )
    texto = re.sub(r"USE\s+\w+\s*;", "", texto, flags=re.IGNORECASE)
    texto = re.sub(
        r"\bid\s+INT\s+AUTO_INCREMENT\s+PRIMARY\s+KEY\b",
        "id INTEGER PRIMARY KEY AUTOINCREMENT",
        texto,
        flags=re.IGNORECASE,
    )
    return texto


def _extrair_selects(sql_text: str) -> list[str]:
    """Extrai declarações SELECT individuais de um script SQL."""
    limpo = _adaptar_mysql_para_sqlite(sql_text)
    comandos = [cmd.strip() for cmd in limpo.split(";") if cmd.strip()]
    return [cmd for cmd in comandos if cmd.upper().startswith("SELECT")]


class TestConsultasFuncionarios(unittest.TestCase):
    """Valida schema, dados iniciais e resultados das 4 consultas exigidas."""

    def setUp(self) -> None:
        self.conn = sqlite3.connect(":memory:")
        self.conn.row_factory = sqlite3.Row

        ddl = _adaptar_mysql_para_sqlite(
            (SQL_DIR / "01_schema_empresa.sql").read_text(encoding="utf-8")
        )
        seed = _adaptar_mysql_para_sqlite(
            (SQL_DIR / "02_seed_funcionarios.sql").read_text(encoding="utf-8")
        )
        self.conn.executescript(ddl)
        self.conn.executescript(seed)

        self.consultas = _extrair_selects(
            (SQL_DIR / "03_consultas_funcionarios.sql").read_text(encoding="utf-8")
        )

    def tearDown(self) -> None:
        self.conn.close()

    def test_estrutura_tabela_e_carga_minima(self) -> None:
        colunas = [
            row["name"]
            for row in self.conn.execute("PRAGMA table_info(funcionarios)").fetchall()
        ]
        self.assertEqual(
            colunas, ["id", "nome", "departamento", "salario", "data_admissao"]
        )

        total = self.conn.execute("SELECT COUNT(*) FROM funcionarios").fetchone()[0]
        self.assertGreaterEqual(total, 5)

        departamentos = {
            row[0]
            for row in self.conn.execute(
                "SELECT DISTINCT departamento FROM funcionarios"
            ).fetchall()
        }
        self.assertGreaterEqual(len(departamentos), 3)

    def test_consulta_1_funcionarios_ti(self) -> None:
        rows = self.conn.execute(self.consultas[0]).fetchall()
        nomes = [row["nome"] for row in rows]
        self.assertEqual(nomes, ["Marcos Teixeira", "Pedro Lima"])

    def test_consulta_2_renomeacao_e_maiusculas(self) -> None:
        cursor = self.conn.execute(self.consultas[1])
        colunas = [desc[0] for desc in cursor.description]
        self.assertEqual(colunas, ["Nome do Funcionário", "Área de Atuação"])

        rows = cursor.fetchall()
        self.assertEqual(len(rows), 5)
        self.assertEqual(rows[0]["Nome do Funcionário"], "ANA SILVA")
        self.assertEqual(rows[0]["Área de Atuação"], "Financeiro")

    def test_consulta_3_total_salarios_por_departamento_ordenado(self) -> None:
        rows = self.conn.execute(self.consultas[2]).fetchall()
        resultado = [(row["departamento"], float(row["total_salarios"])) for row in rows]
        self.assertEqual(
            resultado,
            [
                ("TI", 11500.00),
                ("Financeiro", 9800.00),
                ("Marketing", 4000.00),
            ],
        )

    def test_consulta_4_nomes_iniciados_com_a(self) -> None:
        rows = self.conn.execute(self.consultas[3]).fetchall()
        nomes = [row["nome"] for row in rows]
        self.assertEqual(nomes, ["Ana Silva"])

    def test_script_consolidado_contem_diretivas_obrigatorias(self) -> None:
        conteudo = (SQL_DIR / "script_completo_mysql.sql").read_text(encoding="utf-8")
        self.assertIn("CREATE DATABASE", conteudo.upper())
        self.assertIn("USE EMPRESA", conteudo.upper())
        self.assertIn("CREATE TABLE", conteudo.upper())
        self.assertIn("INSERT INTO FUNCIONARIOS", conteudo.upper())
        self.assertEqual(len(_extrair_selects(conteudo)), 5)


if __name__ == "__main__":
    unittest.main(verbosity=2)
