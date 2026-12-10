-- ============================================================================
-- 03_consultas_funcionarios.sql
-- DQL: Consultas de seleção, strings, agregação, ordenação e busca por padrão
-- ============================================================================

USE empresa;

-- 1. Consulta Simples: listar todos os funcionários do departamento de TI
SELECT
    id,
    nome,
    departamento,
    salario,
    data_admissao
FROM funcionarios
WHERE departamento = 'TI';

-- 2. Renomeação e Operações com Strings: nomes em maiúsculas e aliases
SELECT
    UPPER(nome) AS `Nome do Funcionário`,
    departamento AS `Área de Atuação`
FROM funcionarios;

-- 3. Ordenação e Agrupamento: total de salários por departamento (maior -> menor)
SELECT
    departamento,
    SUM(salario) AS total_salarios
FROM funcionarios
GROUP BY departamento
ORDER BY total_salarios DESC;

-- 4. Consulta com LIKE: funcionários cujo nome começa com a letra 'A'
SELECT
    id,
    nome,
    departamento,
    salario,
    data_admissao
FROM funcionarios
WHERE nome LIKE 'A%';
