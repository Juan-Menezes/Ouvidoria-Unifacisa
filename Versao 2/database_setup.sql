-- Script para criar a tabela de reclamações no banco ouvidoria_unifacisa
-- Execute este script no MySQL antes de usar o sistema

CREATE DATABASE IF NOT EXISTS ouvidoria_unifacisa;
USE ouvidoria_unifacisa;

CREATE TABLE IF NOT EXISTS reclamacoes (
    id INT AUTO_INCREMENT PRIMARY KEY,
    titulo VARCHAR(200) NOT NULL,
    descricao TEXT NOT NULL,
    status VARCHAR(50) DEFAULT 'Pendente',
    data_criacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
