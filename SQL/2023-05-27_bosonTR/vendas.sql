CREATE TABLE vendas (
	Numero INT PRIMARY KEY AUTO_INCREMENT,
    DestinoId INT,
    Embarque DATE,
    Qtd INT,
    FOREIGN KEY (DestinoId) REFERENCES destino(id)
);

INSERT INTO vendas VALUES
(0,1,20180203,3),
(0,7,20180203,2),
(0,5,20180203,1);

ALTER TABLE destino ADD COLUMN Valor DECIMAL(5,2);

SELECT * FROM destino;

UPDATE destino SET 	valor = 100 WHERE id=1;
UPDATE destino SET 	valor = 120 WHERE id=2;
UPDATE destino SET 	valor = 80 WHERE id=3;
UPDATE destino SET 	valor = 90 WHERE id=4;
UPDATE destino SET 	valor = 100 WHERE id=5;
UPDATE destino SET 	valor = 150 WHERE id=6;
UPDATE destino SET 	valor = 120 WHERE id=7;
UPDATE destino SET 	valor = 180 WHERE id=8;
SELECT * FROM destino;

-- Criar função
SET GLOBAL log_bin_trust_function_creators = 1; -- OSVALDO_modification "https://dev.mysql.com/doc/refman/8.0/en/stored-programs-logging.html"
CREATE FUNCTION fn_desc(x DECIMAL(5,2), y INT) 
RETURNS DECIMAL(5,2)
RETURN ((x*y)*0.7); -- Essa função é "insegura" Foi necessario : SET GLOBAL log_bin_trust_function_creators = 1;

SELECT * FROM vendas;
CREATE PROCEDURE proc_desc (VAR_VendaNumero INT)
	SELECT
		(fn_desc(destino.valor, Vendas.Qtd)) As "Valor com desconto",
        destino.Nome As "Destino",
        vendas.Qtd AS "Passagens",
        vendas.Embarque
	FROM VEndas INNER JOIN destino
    ON Vendas.DestinoId = destino.Id
    WHERE Numero = var_VendaNumero;
    
CALL proc_desc(1);
CALL proc_desc(2);
CALL proc_desc(3);

SELECT * FROM vendas;
SHOW FUNCTION STATUS;
DROP FUNCTION fn_desc;
DROP PROCEDURE proc_desc;