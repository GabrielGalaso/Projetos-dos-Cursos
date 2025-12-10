SELECT * FROM reservas;


SELECT COUNT(*) AS reservas FROM reservas;

RENAME TABLE reservas to alugueis;

SELECT AVG (nota),tipo
FROM avaliacoes a
INNER JOIN hospedagens h
ON h.hospedagem_id = a.hospedagem_id
GROUP BY tipo;


DELIMITER $$

CREATE FUNCTION RetornoConstante()
RETURNS VARCHAR (50) DETERMINISTIC
BEGIN
RETURN 'Seja bem-vindo(a)';
END $$

DELIMITER ;

select RetornoConstante();


SELECT ROUND(AVG(NOTA), 2) MediaNotas FROM avaliacoes;

DELIMITER $$

CREATE FUNCTION MediaAvaliacoes()
RETURNS FLOAT DETERMINISTIC
BEGIN

DECLARE media FLOAT;
SELECT ROUND(AVG(NOTA), 2) MediaNotas
INTO media
FROM avaliacoes;
RETURN media;
END $$
DELIMITER ;

select MediaAvaliacoes();

DELIMITER $$

CREATE FUNCTION FormatandoCPF(ClienteID INT)
RETURNS VARCHAR(50) DETERMINISTIC
BEGIN
DECLARE NovoCPF VARCHAR(50);

SET NovoCPF = (
SELECT
CONCAT(SUBSTRING (cpf, 1, 3), '.', SUBSTRING(cpf, 4, 3), '.', SUBSTRING(cpf, 7, 3), '-', 
SUBSTRING(cpf, 10, 2))
FROM clientes
WHERE cliente_id = ClienteID
);
    
return NovoCPF;

END $$
DELIMITER ;

select FormatandoCPF(1) as CPF;

DELIMITER $$

CREATE FUNCTION InfoAluguel(IdAluguel INT)
RETURNS VARCHAR(255) DETERMINISTIC 
BEGIN

	DECLARE NomeCliente VARCHAR(100);
    DECLARE PrecoTotal DECIMAL(10.2);
    DECLARE Dias INT;
    DECLARE ValorDiaria DECIMAL(10.2);
    DECLARE Resultado VARCHAR(255);

	SELECT c.nome, a.preco_total, DATEDIFF(data_fim, data_inicio)
	INTO NomeCliente, PrecoTotal, Dias
    FROM alugueis a 
    JOIN clientes c 
    ON a.cliente_id = c.cliente_id
    WHERE a.reserva_id = IdAluguel;
    
    
   SET ValorDiaria =  PrecoTotal / Dias;
   
   SET Resultado =
   CONCAT('Nome: ', NomeCliente, ', Valor Diário: R$', FORMAT(ValorDiaria,2));
   
   RETURN Resultado;
   
END$$

DELIMITER ;

SELECT InfoAluguel(1);



DELIMITER $$
CREATE FUNCTION CalcularDescontoPorDias(AluguelID INT)
RETURNS INT DETERMINISTIC

BEGIN
DECLARE Desconto INT;
SELECT
        CASE
                WHEN DATEDIFF(data_fim, data_inicio) BETWEEN 4 AND 6 THEN 5
                WHEN DATEDIFF(data_fim, data_inicio) BETWEEN 7 AND 9 THEN 10
                WHEN DATEDIFF(data_fim, data_inicio) >= 10 THEN 15
                ELSE 0
        END
        INTO Desconto
FROM alugueis
WHERE reserva_id = AluguelID;
RETURN Desconto;
END$$

DELIMITER ;

SELECT CalcularDescontoPorDias(3);



DELIMITER $$

CREATE FUNCTION CalcularValorFinalComDesconto(AluguelID INT)
RETURNS DECIMAL(10,2) DETERMINISTIC

BEGIN
DECLARE ValorTotal DECIMAL(10,2);
DECLARE Desconto INT;
DECLARE ValorFinal DECIMAL(10,2);

SELECT preco_total INTO ValorTotal FROM alugueis WHERE reserva_id = AluguelID;
SET Desconto = CalcularDescontoPorDias(AluguelID);
SET ValorFinal = ValorTotal - (ValorTotal * Desconto / 100);

RETURN ValorFinal;
END$$

DELIMITER ;

SELECT CalcularValorFinalComDesconto(1);

 --
 
 
 CREATE TABLE resumo_aluguel (
    reserva_id VARCHAR(255),
    cliente_id VARCHAR(255),
    valor_total DECIMAL(10,2),
    desconto_aplicado DECIMAL(10,2),
    valor_final DECIMAL(10,2),
     PRIMARY KEY (reserva_id, cliente_id),
    FOREIGN KEY (reserva_id) REFERENCES alugueis(reserva_id),
    FOREIGN KEY (cliente_id) REFERENCES clientes(cliente_id)
);







DELIMITER $$

CREATE TRIGGER AtualizarResumoAluguel
AFTER INSERT ON alugueis
FOR EACH ROW
BEGIN

DECLARE Desconto INT;
DECLARE ValorFinal DECIMAL(10,2);

SET Desconto = CalcularDescontoPorDias(NEW.reserva_id);
SET ValorFinal = CalcularValorFinalComDesconto(NEW.reserva_id);

INSERT INTO resumo_aluguel(reserva_id, cliente_id, valor_total, desconto_aplicado,  valor_final)
VALUES(NEW.reserva_id, NEW.cliente_id, NEW.preco_total, Desconto, valorFinal);

END$$

DELIMITER ; 

SELECT * FROM resumo_aluguel;

INSERT INTO alugueis (reserva_id, cliente_id, hospedagem_id, data_inicio, data_fim, preco_total)
VALUES (1000021, 42, 15, '2024-01-01', '2024-01-08', 3000.00);




DELIMITER $$ 
CREATE FUNCTION CalcularValorFinalComDesconto(AluguelID INT)
RETURNS DECIMAL(10,2) DETERMINISTIC
BEGIN
  DECLARE ValorTotal DECIMAL(10,2);
  DECLARE Desconto INT;
  DECLARE ValorFinal DECIMAL(10,2);

  SELECT preco_total INTO ValorTotal FROM alugueis WHERE aluguel_id = AluguelID;

  SET Desconto = CalcularDescontoPorDias(AluguelID);

  SET ValorFinal = ValorTotal - (ValorTotal * Desconto / 100);

  RETURN ValorFinal;
END$$

DELIMITER ;

SELECT CalcularValorFinalComDesconto;

SELECT * FROM alugueis;