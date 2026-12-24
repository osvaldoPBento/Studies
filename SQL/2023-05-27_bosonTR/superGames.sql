CREATE DATABASE SuperGames;
USE SuperGames;

CREATE TABLE localizacao (
Id INT PRIMARY KEY AUTO_INCREMENT,
Secao VARCHAR(50) NOT NULL,
Prateleira INT NOT NULL
);

CREATE TABLE jogo (
Cod INT PRIMARY KEY AUTO_INCREMENT,
Nome VARCHAR(50) NOT NULL,
Valor DECIMAL(6, 2) NOT NULL,
Localizacao_Id INT NOT NULL,
FOREIGN KEY (Localizacao_Id)
REFERENCES Localizacao (Id)
);

INSERT localizacao VALUES (0, "Guerra", "001"),
(0, "Guerra", "002"),
(0, "Aventura", "100"),
(0, "Aventura", "101"),
(0, "RPG", "150"),
(0, "RPG", "151"),
(0, "Plataforma 2D", "200"),
(0, "Plataforma 2D", "201");

INSERT jogo VALUES (0, "COD 3", 125.00, 1),
(0, "BF 1", 150.00, 2),
(0, "Zelda BotW", 200.00, 3),
(0, "Zelda OoT", 99.00, 4),
(0, "Chrono T", 205.00, 5);


SELECT * FROM localizacao;
SELECT * FROM jogo;

SELECT jogo.nome, localizacao.prateleira
FROM jogo INNER JOIN localizacao
ON localizacao.id = jogo.localizacao_Id;

SELECT jogo.nome
FROM jogo INNER JOIN localizacao
ON localizacao.id = jogo.localizacao_Id
WHERE secao = 'Aventura';

SELECT localizacao.secao, localizacao.prateleira, jogo.nome
FROM localizacao LEFT JOIN jogo
ON localizacao.Id = jogo.localizacao_Id
ORDER BY jogo.nome ASC;

SELECT * FROM jogo;
SELECT * FROM localizacao;
-- Desenvolver uma função de agregação que retorne a quantidade
-- de registros na tabela jogo.
SELECT COUNT(*) FROM JOGO;

SELECT MAX(valor) AS "Maior Valor" FROM jogo;

SELECT MIN(valor) AS "Menor Valor" FROM jogo;

SELECT AVG(valor) AS "MédiaGuerra"
FROM jogo INNER JOIN localizacao
ON localizacao.id = jogo.localizacao_id
WHERE localizacao.secao = "Guerra";

SELECT SUM(valor) AS "TOTAL" FROM jogo;

USE superGames;
SELECT * FROM localizacao;
INSERT jogo VALUES
(0, "Super Metroid", 205.00, 7),
(0, "DKC 2", 100.00, 8),
(0, "FF XV", 120.00, 5),
(0, "Xenoblade 2", 199.00, 6);

SELECT * FROM jogo;

UPDATE jogo SET valor = valor * 0.5
WHERE nome = 'BF 1'; -- didn't work !SAFE MODE ?Could it be a COMMIT case?

UPDATE jogo SET valor = valor * 0.5
WHERE nome = 'COD 3'; -- didn't work !SAFE MODE ?Could it be a COMMIT case?

SELECT * FROM jogo;

CREATE TABLE promocao (
Promo INT PRIMARY KEY AUTO_INCREMENT,
Cod_Jogo INT NOT NULL,
FOREIGN KEY (Cod_Jogo)
REFERENCES Jogo (Cod)
);

INSERT promocao VALUES
(0, 1),
(0, 2);

SELECT * FROM promocao;

SELECT
jogo.nome AS 'Título',
jogo.valor AS 'Preço'
FROM
jogo
WHERE
jogo.COD IN (SELECT Cod_Jogo FROM promocao);
