CREATE DATABASE IF NOT EXISTS guiatur
DEFAULT CHARSET = utf8mb4
DEFAULT COLLATE = utf8mb4_general_ci;

SHOW CREATE DATABASE guiatur;

USE guiatur;

CREATE TABLE IF NOT EXISTS pais (
id INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
nome VARCHAR(50) NOT NULL DEFAULT '',
continente ENUM('Ásia', 'Europa', 'América', 'África', 'Oceania', 'Antártica') NOT NULL DEFAULT 'América',
codigo CHAR(3) NOT NULL DEFAULT ''
);

 
CREATE TABLE IF NOT EXISTS estado (
id INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
nome VARCHAR(50) NOT NULL DEFAULT '',
sigla CHAR(2) NOT NULL DEFAULT ''
);

CREATE TABLE IF NOT EXISTS cidade (
id INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
nome VARCHAR(50) NOT NULL DEFAULT '',
populacao INT NOT NULL DEFAULT '0'
);

CREATE TABLE IF NOT EXISTS ponto_tur (
id INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
nome VARCHAR(50) NOT NULL DEFAULT '',
populacao INT NOT NULL DEFAULT '0',
tipo ENUM('Atrativo', 'Serviço', 'Equipamento', 'Infraestrutura', 'Instituição', 'Organização'),
publicado ENUM('Não', 'Sim') NOT NULL DEFAULT 'Não'
);

CREATE TABLE coordenada (
latitude FLOAT,
longitude FLOAT
);

USE guiatur;
SHOW TABLES FROM guiatur;
DESCRIBE pais;

INSERT INTO pais (nome, continente, codigo)
VALUES
('Brasil', 'América', 'BRA'),
('Índia', 'Ásia', 'IDN'),
('China', 'Ásia', 'CHI'),
('Japão', 'Ásia', 'JPN');

SELECT * FROM pais;

INSERT INTO estado (nome, sigla)
VALUES('Maranhão', 'MA'),
('São Paulo', 'SP'),
('Santa Catarina', 'SC'),
('Rio de Janeiro', 'RJ');

SELECT * FROM estado;

INSERT INTO cidade (nome, populacao)
VALUES('Sorocaba', 700000),
('Déli', 26000000),
('Xangai', 22000000),
('Tóquio', 38000000);

SELECT * FROM cidade;

INSERT INTO ponto_tur (nome, tipo)
VALUES('Quinzinho de Barros', 'Instituição'),
('Parque Estadual do Jalapão', 'Atrativo'),
('Torre Eiffel', 'Atrativo'),
('Fogo de Chão', 'Serviço');
SELECT * FROM ponto_tur;

-- alterar para atrativo o primeiro ponto turístico
UPDATE ponto_tur SET tipo = 'Atrativo' 	WHERE id=1 ;
SELECT * FROM ponto_tur;

-- alterar o segundo país (Índia) para ter o cód. 'IND'
UPDATE pais SET codigo = 'IND' WHERE id = 2;
SELECT * FROM pais;

-- deletar a primeira cidade
DELETE FROM cidade WHERE id=1;
SELECT * FROM cidade;

USE guiatur;

CREATE TABLE IF NOT EXISTS linguagemPais (
id INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
codigoPais INT,
linguagem VARCHAR(30) NOT NULL DEFAULT '',
oficial ENUM('Sim', 'Não') NOT NULL DEFAULT'Não'
);

ALTER TABLE linguagemPais ADD CONSTRAINT FK_linguagemPais
FOREIGN KEY (codigoPais) REFERENCES pais(id);

DESCRIBE linguagemPais;
DESCRIBE pais;

ALTER TABLE linguagemPais
MODIFY codigoPais INT NOT NULL;

ALTER TABLE linguagemPais DROP FOREIGN KEY FK_linguagemPais;
DROP TABLE linguagemPais;

USE guiatur;

INSERT INTO ponto_tur (nome, coordenada)
VALUES ('Ponte da Amizade', POINT (1.123456,3.434343));

SELECT * FROM ponto_tur;
SELECT *, ST_AsText(coordenada) FROM ponto_tur; -- "ST_AsText()" Replaced "AsText()" since MySql 8.0+ / font:"https://github.com/dimitri/pgloader/issues/1029"

ALTER TABLE ponto_tur ADD coordenada POINT;
DESCRIBE ponto_tur;
DROP TABLE IF EXISTS coordenada;

DESCRIBE pais;
ALTER TABLE pais ADD interesse ENUM('0', '1', '2', '3', '4', '5', '6', '7', '8', '9', '10');

DESCRIBE cidade;
ALTER TABLE cidade ADD melhoresRest VARCHAR(300) DEFAULT ''; 

INSERT INTO ponto_tur (nome, coordenada) VALUES ('Ponte da Amizade', POINT (1.123456,3,434343));

