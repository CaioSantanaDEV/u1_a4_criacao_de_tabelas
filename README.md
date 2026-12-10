# Sistema de Gestão de Funcionários — DDL, DML e Consultas Analíticas em MySQL

Provisionamento de schema relacional (`empresa.funcionarios`), carga inicial e consultas analíticas em MySQL com validação automatizada em suíte `unittest`.

## Problema vs. Solução

* **Problema:** Sistemas corporativos dependem de consultas SQL precisas para filtrar equipes, padronizar exibições textuais, consolidar folhas salariais por centro de custo e localizar registros por prefixo sem expor dados inconsistentes.
* **Solução:** Modelagem da tabela `funcionarios` com tipagem estrita (`DECIMAL(10, 2)` para valores monetários e `DATE` para admissão), separação modular dos scripts (`DDL`, `DML` e `DQL`) e suíte de testes unitários para validar estrutura, carga mínima e resultados esperados antes da execução no SGBD alvo.

## Decisões Técnicas

* **Separação de responsabilidades SQL:** Os scripts foram divididos em `01_schema_empresa.sql` (DDL), `02_seed_funcionarios.sql` (DML) e `03_consultas_funcionarios.sql` (DQL), mantendo `script_completo_mysql.sql` apenas como artefato de conveniência para execução única no MyCompiler ou MySQL Workbench.
* **Tipagem monetária exata:** Uso de `DECIMAL(10, 2)` no campo `salario` em vez de tipos de ponto flutuante (`FLOAT`/`DOUBLE`), evitando erros de arredondamento em agregações (`SUM`).
* **Validação automatizada pré-execução:** A suíte `tests/test_consultas_funcionarios.py` adapta as diretivas MySQL para SQLite em memória, garantindo integridade do schema, contagem mínima de registros, aliases exatos (`Nome do Funcionário`, `Área de Atuação`) e ordenação decrescente da folha por departamento.

## Modelo Relacional

```mermaid
erDiagram
    FUNCIONARIOS {
        INT id PK "AUTO_INCREMENT"
        VARCHAR(100) nome "NOT NULL"
        VARCHAR(50) departamento "NOT NULL"
        DECIMAL(10_2) salario "NOT NULL"
        DATE data_admissao "NOT NULL"
    }
```

## Estrutura do Projeto

```text
atividades_online/
├── docs/
│   └── images/                      # Evidências visuais (prints recortados do MySQL)
├── sql/
│   ├── 01_schema_empresa.sql        # Criação do banco `empresa` e tabela `funcionarios`
│   ├── 02_seed_funcionarios.sql     # Carga inicial com 5 registros em 3 departamentos
│   ├── 03_consultas_funcionarios.sql# 4 consultas exigidas (WHERE, UPPER/AS, SUM/GROUP BY, LIKE)
│   └── script_completo_mysql.sql    # Script consolidado para MySQL Workbench / MyCompiler
├── tests/
│   └── test_consultas_funcionarios.py # Suíte unittest validando DDL, DML e DQL
├── .gitignore
└── README.md
```

## Execução Determinística

### 1. Validar regras e consultas localmente (Python 3 + unittest)

```bash
python -m unittest discover -s tests -v
```

### 2. Executar no MySQL (Workbench ou CLI)

```bash
mysql -u root -p < sql/script_completo_mysql.sql
```

> Para execução online sem instalação local, copie o conteúdo de `sql/script_completo_mysql.sql` para o [MyCompiler MySQL](https://www.mycompiler.io/pt/new/mysql).

## Evidências de Execução (MySQL via MyCompiler)

| Etapa | Evidência |
| :--- | :--- |
| Criação da tabela, carga inicial e `SELECT *` | ![Criação e carga](docs/images/fig1_criacao_carga.png) |
| Consulta 1 — Filtro por departamento (`TI`) | ![Filtro TI](docs/images/fig2_consulta_ti.png) |
| Consulta 2 — `UPPER` e aliases (`AS`) | ![UPPER e AS](docs/images/fig3_consulta_upper_alias.png) |
| Consulta 3 — `SUM`, `GROUP BY` e `ORDER BY DESC` | ![Soma por departamento](docs/images/fig4_consulta_soma_grupo.png) |
| Consulta 4 — Busca por prefixo (`LIKE 'A%'`) | ![Filtro LIKE](docs/images/fig5_consulta_like.png) |
