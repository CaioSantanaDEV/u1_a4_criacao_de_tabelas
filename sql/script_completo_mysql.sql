-- ============================================================================
-- script_completo_mysql.sql
-- Script consolidado para execução direta no MySQL Workbench ou MyCompiler
-- ============================================================================

-- 1. Criação e seleção do banco de dados
CREATE DATABASE IF NOT EXISTS empresa;
USE empresa;

-- 2. Criação da tabela funcionarios
CREATE TABLE IF NOT EXISTS funcionarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    departamento VARCHAR(50) NOT NULL,
    salario DECIMAL(10, 2) NOT NULL,
    data_admissao DATE NOT NULL
);

-- 3. Inserção de dados fictícios (5 funcionários, 3 departamentos)
INSERT INTO funcionarios (nome, departamento, salario, data_admissao) VALUES
    ('Ana Silva', 'Financeiro', 5000.00, '2018-03-15'),
    ('Marcos Teixeira', 'TI', 7000.00, '2019-06-23'),
    ('Leticia Souza', 'Marketing', 4000.00, '2020-12-01'),
    ('Pedro Lima', 'TI', 4500.00, '2021-05-11'),
    ('Carla Gomes', 'Financeiro', 4800.00, '2017-02-20');

-- 4. Conferência geral da tabela
SELECT * FROM funcionarios;

-- 5. Consulta Simples: funcionários do departamento de TI
SELECT id, nome, departamento, salario, data_admissao
FROM funcionarios
WHERE departamento = 'TI';

-- 6. Renomeação e Operações com Strings
SELECT
    UPPER(nome) AS `Nome do Funcionário`,
    departamento AS `Área de Atuação`
FROM funcionarios;

-- 7. Ordenação e Agrupamento: total de salários por departamento (maior -> menor)
SELECT
    departamento,
    SUM(salario) AS total_salarios
FROM funcionarios
GROUP BY departamento
ORDER BY total_salarios DESC;

-- 8. Consulta com LIKE: funcionários cujo nome começa com 'A'
SELECT id, nome, departamento, salario, data_admissao
FROM funcionarios
WHERE nome LIKE 'A%';
