ADD [COLUMN] (nome_coluna definição_coluna...)

CHANGE [COLUMN] nome_antigo nome_novo definição_coluna

DROP [COLUMN] nome_coluna

RENAME COLUMN antigo_nome_coluna TO novo_nome_coluna

ALTER TABLE pessoas CHANGE antigo novo BIGINT NOT NUL;

ALTER TABLE pessoas MODIFY nome INT NOT NULL;

ALTER TABLE pessoas RENAME COLUMN novo TO antigo;

ALTER TABLE pessoas ADD (NOME char(20) NOT NULL);

ALTER TABLE pessoas DROP COLUMN nome;
