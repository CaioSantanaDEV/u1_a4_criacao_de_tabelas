-- ============================================================================
-- 01_schema_empresa.sql
-- DDL: Criação do banco de dados `empresa` e da tabela `funcionarios`
-- SGBD alvo: MySQL 8.x
-- ============================================================================

CREATE DATABASE IF NOT EXISTS empresa
    DEFAULT CHARACTER SET utf8mb4
    DEFAULT COLLATE utf8mb4_unicode_ci;

USE empresa;

CREATE TABLE IF NOT EXISTS funcionarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    departamento VARCHAR(50) NOT NULL,
    salario DECIMAL(10, 2) NOT NULL,
    data_admissao DATE NOT NULL
);
