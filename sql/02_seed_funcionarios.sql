-- ============================================================================
-- 02_seed_funcionarios.sql
-- DML: Carga inicial de funcionários para testes e consultas analíticas
-- ============================================================================

USE empresa;

INSERT INTO funcionarios (nome, departamento, salario, data_admissao) VALUES
    ('Ana Silva', 'Financeiro', 5000.00, '2018-03-15'),
    ('Marcos Teixeira', 'TI', 7000.00, '2019-06-23'),
    ('Leticia Souza', 'Marketing', 4000.00, '2020-12-01'),
    ('Pedro Lima', 'TI', 4500.00, '2021-05-11'),
    ('Carla Gomes', 'Financeiro', 4800.00, '2017-02-20');
