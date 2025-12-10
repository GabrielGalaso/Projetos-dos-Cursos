 
 CALL alo_mundo;
 
 CALL listaClientes;
 
 CALL tiposDados;
 
 CALL dataHora;
 
 
USE `insigt_places`;
DROP procedure IF EXISTS `insigt_places`.`novaAluguel_21`;
DELIMITER $$
USE `insigt_places`$$
CREATE DEFINER=`root`@`localhost` PROCEDURE `novaAluguel_21`()
BEGIN
	DECLARE vAlguel VARCHAR(10) DEFAULT 10001;
    DECLARE vCliente VARCHAR(10) DEFAULT 1002;
    DECLARE vHospedagem VARCHAR(10) DEFAULT 8635;
    DECLARE vDataInicio DATE DEFAULT '2025-03-01';
    DECLARE vDataFinal DATE DEFAULT '2025-03-01';
    DECLARE vPrecoTotal DECIMAL(10,2) DEFAULT 550.23;
    SELECT  vAlguel,  vCliente, vHospedagem, vDataInicio, vDataFinal, vPrecoTotal,
    vPrecoTotal;
END$$

DELIMITER ;

INSERT INTO reservas VALUE ('10001', '1002', '8635', '2025-03-01', '2025-03-01', 550.23);

USE `insigt_places`;
DROP procedure IF EXISTS `insigt_places`.`novaAluguel_22`;
DELIMITER $$
USE `insigt_places`$$
CREATE DEFINER=`root`@`localhost` PROCEDURE `novaAluguel_22`()
BEGIN
	DECLARE vAlguel VARCHAR(10) DEFAULT 10001;
    DECLARE vCliente VARCHAR(10) DEFAULT 1002;
    DECLARE vHospedagem VARCHAR(10) DEFAULT 8635;
    DECLARE vDataInicio DATE DEFAULT '2025-03-01';
    DECLARE vDataFinal DATE DEFAULT '2025-03-01';
    DECLARE vPrecoTotal DECIMAL(10,2) DEFAULT 550.23;
    INSERT INTO reservas VALUE (vAlguel, vCliente, vHospedagem, vDataInicio,
    vDataFinal, vPrecoTotal);
END$$

DELIMITER ;

SELECT * FROM reservas WHERE reserva_id = 10001;

CALL novaAluguel_22;


USE `insigt_places`;
DROP procedure IF EXISTS `insigt_places`.`novaAluguel_23`;
DELIMITER $$
USE `insigt_places`$$
CREATE DEFINER=`root`@`localhost` PROCEDURE `novaAluguel_23`
(vAlguel VARCHAR(10), vCliente VARCHAR(10), vHospedagem VARCHAR(10), vDataInicio DATE,
vDataFinal DATE, vPrecoTotal DECIMAL(10,2))
BEGIN
    INSERT INTO reservas VALUE (vAlguel, vCliente, vHospedagem, vDataInicio,
    vDataFinal, vPrecoTotal);
END$$

DELIMITER ;

-- 10002

CALL novaAluguel_23('10002', '1003', '8635', '2025-03-05', '2025-03-06', 600);

SELECT * FROM reservas WHERE reserva_id = '10002';



SELECT DATEDIFF ('2023-04-03', '2023-04-01') AS diferenca_dias; 

USE `insigt_places`;
DROP procedure IF EXISTS `insigt_places`.`novaAluguel_24`;
DELIMITER $$
USE `insigt_places`$$
CREATE DEFINER=`root`@`localhost` PROCEDURE `novaAluguel_24`
(vAlguel VARCHAR(10), vCliente VARCHAR(10), vHospedagem VARCHAR(10), vDataInicio DATE,
vDataFinal DATE, vPrecoUnitario DECIMAL(10,2))
BEGIN
	DECLARE vDias INTEGER DEFAULT 0;
    DECLARE vPrecoTotal DECIMAL(10,2);
    SET vDias = (SELECT DATEDIFF (vDataFinal, vDataInicio));
    SET vPrecoTotal = vDias * vPrecoUnitario;
    INSERT INTO reservas VALUE (vAlguel, vCliente, vHospedagem, vDataInicio,
    vDataFinal, vPrecoTotal);
END$$

DELIMITER ;

CALL novaAluguel_24('10004', '1003', '8635', '2023-03-13', '2023-03-16', 40);

SELECT * FROM reservas WHERE reserva_id = '10004';




USE `insigt_places`;
DROP procedure IF EXISTS `insigt_places`.`novaAluguel_25`;
DELIMITER $$
USE `insigt_places`$$
CREATE DEFINER=`root`@`localhost` PROCEDURE `novaAluguel_25`
(vAlguel VARCHAR(10), vCliente VARCHAR(10), vHospedagem VARCHAR(10), vDataInicio DATE,
vDataFinal DATE, vPrecoUnitario DECIMAL(10,2))
BEGIN
	DECLARE vDias INTEGER DEFAULT 0;
    DECLARE vPrecoTotal DECIMAL(10,2);
    DECLARE vMensagem VARCHAR(100);
    DECLARE EXIT HANDLER FOR 1452
    BEGIN
		SET vMensagem = 'Problema de chave estrangeira associado a alguma entidade da base.';
        SELECT vMensagem;
    END;
    SET vDias = (SELECT DATEDIFF (vDataFinal, vDataInicio));
    SET vPrecoTotal = vDias * vPrecoUnitario;
    INSERT INTO reservas VALUE (vAlguel, vCliente, vHospedagem, vDataInicio,
    vDataFinal, vPrecoTotal);
    SET vMensagem = 'Aluguel incluido na base com sucesso.';
        SELECT vMensagem;
END$$
DELIMITER ;

SELECT * FROM reservas WHERE reserva_id = '10001';
CALL novaAluguel_25('10005', '1004', '8635', '2023-03-17', '2023-03-25', 40);



USE `insigt_places`;
DROP procedure IF EXISTS `insigt_places`.`novaAluguel_31`;
DELIMITER $$
USE `insigt_places`$$
CREATE DEFINER=`root`@`localhost` PROCEDURE `novaAluguel_31`
(vAlguel VARCHAR(10), vClienteNome VARCHAR(150), vHospedagem VARCHAR(10), vDataInicio DATE,
vDataFinal DATE, vPrecoUnitario DECIMAL(10,2))
BEGIN
	DECLARE vCliente VARCHAR(150);
    
	DECLARE vDias INTEGER DEFAULT 0;
    DECLARE vPrecoTotal DECIMAL(10,2);
    DECLARE vMensagem VARCHAR(100);
    DECLARE EXIT HANDLER FOR 1452
    BEGIN
		SET vMensagem = 'Problema de chave estrangeira associado a alguma entidade da base.';
        SELECT vMensagem;
    END;
    SET vDias = (SELECT DATEDIFF (vDataFinal, vDataInicio));
    SET vPrecoTotal = vDias * vPrecoUnitario;
    
    SELECT cliente_id INTO vCliente FROM clientes WHERE nome = vClienteNome;
    
    INSERT INTO reservas VALUE (vAlguel, vCliente, vHospedagem, vDataInicio,
    vDataFinal, vPrecoTotal);
    SET vMensagem = 'Aluguel incluido na base com sucesso.';
        SELECT vMensagem;
END$$
DELIMITER ;


SELECT * FROM reservas WHERE reserva_id = '10007';
CALL novaAluguel_31('10007', 'Luana Moura', '8635', '2023-03-26', '2023-03-30', 40);








USE `insigt_places`;
DROP procedure IF EXISTS `insigt_places`.`novaAluguel_33`;
DELIMITER $$
USE `insigt_places`$$
CREATE DEFINER=`root`@`localhost` PROCEDURE `novaAluguel_33`
(vAlguel VARCHAR(10), vClienteNome VARCHAR(150), vHospedagem VARCHAR(10), vDataInicio DATE,
vDataFinal DATE, vPrecoUnitario DECIMAL(10,2))
BEGIN
	DECLARE vCliente VARCHAR(150);
    DECLARE vNumCliente INTEGER;
	DECLARE vDias INTEGER DEFAULT 0;
    DECLARE vPrecoTotal DECIMAL(10,2);
    DECLARE vMensagem VARCHAR(100);
    DECLARE EXIT HANDLER FOR 1452
    BEGIN
		SET vMensagem = 'Problema de chave estrangeira associado a alguma entidade da base.';
        SELECT vMensagem;
    END;
    SET vNumCliente = (SELECT COUNT(*) FROM clientes WHERE nome = vClienteNome);
    IF vNumCliente > 1 THEN
		SET vMensagem = 'Este cliente não pode ser usado para incluir o aluguel pelo nome.';
        SELECT vMensagem;
        ELSEIF vNumCliente = 0 THEN
        SET vMensagem = 'Este cliente não pode ser usado para incluir o aluguel porque não existe.';
        SELECT vMensagem;
        ELSE
			SET vDias = (SELECT DATEDIFF (vDataFinal, vDataInicio));
			SET vPrecoTotal = vDias * vPrecoUnitario;
    
			SELECT cliente_id INTO vCliente FROM clientes WHERE nome = vClienteNome;
    
			INSERT INTO reservas VALUE (vAlguel, vCliente, vHospedagem, vDataInicio,
			vDataFinal, vPrecoTotal);
			SET vMensagem = 'Aluguel incluido na base com sucesso.';
			SELECT vMensagem;
        END IF;
END$$
DELIMITER ;

CALL novaAluguel_32('10007', 'Júlia Pires', '8635', '2023-03-30', '2023-04-04', 40);



CALL novaAluguel_33('10007', 'Victorino Vila', '8635', '2023-03-30', '2023-04-04', 40);







USE `insigt_places`;
DROP procedure IF EXISTS `insigt_places`.`novaAluguel_34`;
DELIMITER $$
USE `insigt_places`$$
CREATE DEFINER=`root`@`localhost` PROCEDURE `novaAluguel_34`
(vAlguel VARCHAR(10), vClienteNome VARCHAR(150), vHospedagem VARCHAR(10), vDataInicio DATE,
vDataFinal DATE, vPrecoUnitario DECIMAL(10,2))
BEGIN
	DECLARE vCliente VARCHAR(150);
    DECLARE vNumCliente INTEGER;
	DECLARE vDias INTEGER DEFAULT 0;
    DECLARE vPrecoTotal DECIMAL(10,2);
    DECLARE vMensagem VARCHAR(100);
    DECLARE EXIT HANDLER FOR 1452
    BEGIN
		SET vMensagem = 'Problema de chave estrangeira associado a alguma entidade da base.';
        SELECT vMensagem;
    END;
    
    SET vNumCliente = (SELECT COUNT(*) FROM clientes WHERE nome = vClienteNome);
    CASE vNumCliente
    WHEN 0 THEN
		SET vMensagem = 'Este cliente não pode ser usado para incluir o aluguel porque não existe.';
		SELECT vMensagem;
	WHEN 1 THEN
		SET vDias = (SELECT DATEDIFF (vDataFinal, vDataInicio));
			SET vPrecoTotal = vDias * vPrecoUnitario;
    
			SELECT cliente_id INTO vCliente FROM clientes WHERE nome = vClienteNome;
    
			INSERT INTO reservas VALUE (vAlguel, vCliente, vHospedagem, vDataInicio,
			vDataFinal, vPrecoTotal);
			SET vMensagem = 'Aluguel incluido na base com sucesso.';
			SELECT vMensagem;
	ELSE
       SET vMensagem = 'Este cliente não pode ser usado para incluir o aluguel porque não existe.';
		SELECT vMensagem; 
	END CASE;
        
END$$
DELIMITER ;

CALL novaAluguel_34('10007', 'Victorino Vila', '8635', '2023-03-30', '2023-04-04', 40);





USE `insigt_places`;
DROP procedure IF EXISTS `insigt_places`.`novaAluguel_35`;
DELIMITER $$
USE `insigt_places`$$
CREATE DEFINER=`root`@`localhost` PROCEDURE `novaAluguel_35`
(vAlguel VARCHAR(10), vClienteNome VARCHAR(150), vHospedagem VARCHAR(10), vDataInicio DATE,
vDataFinal DATE, vPrecoUnitario DECIMAL(10,2))
BEGIN
	DECLARE vCliente VARCHAR(150);
    DECLARE vNumCliente INTEGER;
	DECLARE vDias INTEGER DEFAULT 0;
    DECLARE vPrecoTotal DECIMAL(10,2);
    DECLARE vMensagem VARCHAR(100);
    DECLARE EXIT HANDLER FOR 1452
    BEGIN
		SET vMensagem = 'Problema de chave estrangeira associado a alguma entidade da base.';
        SELECT vMensagem;
    END;
    
    SET vNumCliente = (SELECT COUNT(*) FROM clientes WHERE nome = vClienteNome);
    CASE 
    WHEN vNumCliente = 0 THEN
		SET vMensagem = 'Este cliente não pode ser usado para incluir o aluguel porque não existe.';
		SELECT vMensagem;
	WHEN vNumCliente = 1 THEN
		SET vDias = (SELECT DATEDIFF (vDataFinal, vDataInicio));
			SET vPrecoTotal = vDias * vPrecoUnitario;
    
			SELECT cliente_id INTO vCliente FROM clientes WHERE nome = vClienteNome;
    
			INSERT INTO reservas VALUE (vAlguel, vCliente, vHospedagem, vDataInicio,
			vDataFinal, vPrecoTotal);
			SET vMensagem = 'Aluguel incluido na base com sucesso.';
			SELECT vMensagem;
	WHEN vNumCliente > 1 THEN
       SET vMensagem = 'Este cliente não pode ser usado para incluir o aluguel porque não existe.';
		SELECT vMensagem; 
	END CASE;
        
END$$
DELIMITER ;


CALL novaAluguel_35('10007', 'Victorino Vila', '8635', '2023-03-30', '2023-04-04', 40);





SELECT '2023-01-01' + INTERVAL 5 DAY;


USE `insigt_places`;
DROP procedure IF EXISTS `insigt_places`.`novaAluguel_41`;
DELIMITER $$
USE `insigt_places`$$
CREATE DEFINER=`root`@`localhost` PROCEDURE `novaAluguel_41`
(vAlguel VARCHAR(10), vClienteNome VARCHAR(150), vHospedagem VARCHAR(10), vDataInicio DATE,
vDias INTEGER, vPrecoUnitario DECIMAL(10,2))
BEGIN
	DECLARE vCliente VARCHAR(150);
    DECLARE vNumCliente INTEGER;
	DECLARE vDataFinal DATE;
    DECLARE vPrecoTotal DECIMAL(10,2);
    DECLARE vMensagem VARCHAR(100);
    DECLARE EXIT HANDLER FOR 1452
    BEGIN
		SET vMensagem = 'Problema de chave estrangeira associado a alguma entidade da base.';
        SELECT vMensagem;
    END;
    
    SET vNumCliente = (SELECT COUNT(*) FROM clientes WHERE nome = vClienteNome);
    CASE 
    WHEN vNumCliente = 0 THEN
		SET vMensagem = 'Este cliente não pode ser usado para incluir o aluguel porque não existe.';
		SELECT vMensagem;
	WHEN vNumCliente = 1 THEN
			-- SET vDias = (SELECT DATEDIFF (vDataFinal, vDataInicio));
            SET vDataFinal = (SELECT vDataInicio + INTERVAL vDias DAY);
            
			SET vPrecoTotal = vDias * vPrecoUnitario;
    
			SELECT cliente_id INTO vCliente FROM clientes WHERE nome = vClienteNome;
    
			INSERT INTO reservas VALUE (vAlguel, vCliente, vHospedagem, vDataInicio,
			vDataFinal, vPrecoTotal);
			SET vMensagem = 'Aluguel incluido na base com sucesso.';
			SELECT vMensagem;
	WHEN vNumCliente > 1 THEN
       SET vMensagem = 'Este cliente não pode ser usado para incluir o aluguel porque não existe.';
		SELECT vMensagem; 
	END CASE;
        
END$$
DELIMITER ;

CALL novaAluguel_41('10008', 'Rafael Peixoto', '8635', '2023-04-05', 5, 40);
 
SELECT * FROM reservas WHERE reserva_id = '10008';




SELECT DAYOFWEEK(STR_TO_DATE('2023-01-01', '%Y-%m-%d'));



USE `insigt_places`;
DROP procedure IF EXISTS `insigt_places`.`novaAluguel_42`;
DELIMITER $$
USE `insigt_places`$$
CREATE DEFINER=`root`@`localhost` PROCEDURE `novaAluguel_42`
(vAlguel VARCHAR(10), vClienteNome VARCHAR(150), vHospedagem VARCHAR(10), vDataInicio DATE,
vDias INTEGER, vPrecoUnitario DECIMAL(10,2))
BEGIN
	DECLARE vCliente VARCHAR(150);
    DECLARE vContador INTEGER;
    DECLARE vDiaSemana INTEGER;
    DECLARE vNumCliente INTEGER;
	DECLARE vDataFinal DATE;
    DECLARE vPrecoTotal DECIMAL(10,2);
    DECLARE vMensagem VARCHAR(100);
    DECLARE EXIT HANDLER FOR 1452
    BEGIN
		SET vMensagem = 'Problema de chave estrangeira associado a alguma entidade da base.';
        SELECT vMensagem;
    END;
    
    SET vNumCliente = (SELECT COUNT(*) FROM clientes WHERE nome = vClienteNome);
    CASE 
    WHEN vNumCliente = 0 THEN
		SET vMensagem = 'Este cliente não pode ser usado para incluir o aluguel porque não existe.';
		SELECT vMensagem;
	WHEN vNumCliente = 1 THEN
			-- SET vDias = (SELECT DATEDIFF (vDataFinal, vDataInicio));
            -- SET vDataFinal = (SELECT vDataInicio + INTERVAL vDias DAY);
            
            SET vContador = 1;
            SET vDataFinal = vDataInicio;
            WHILE vContador < vDias
            DO
				SET vDiaSemana = (SELECT DAYOFWEEK(STR_TO_DATE(vDataFinal, '%Y-%m-%d')));
                IF (vDiaSemana <> 7 AND vDiaSemana <> 1) THEN
					SET vContador = vContador +1;
                    END IF;
                    SET vDataFinal = (SELECT vDataFinal + INTERVAL 1 DAY);
			END WHILE;
            
            
			SET vPrecoTotal = vDias * vPrecoUnitario;
    
			SELECT cliente_id INTO vCliente FROM clientes WHERE nome = vClienteNome;
    
			INSERT INTO reservas VALUE (vAlguel, vCliente, vHospedagem, vDataInicio,
			vDataFinal, vPrecoTotal);
			SET vMensagem = 'Aluguel incluido na base com sucesso.';
			SELECT vMensagem;
	WHEN vNumCliente > 1 THEN
       SET vMensagem = 'Este cliente não pode ser usado para incluir o aluguel porque não existe.';
		SELECT vMensagem; 
	END CASE;
        
END$$
DELIMITER ;

CALL novaAluguel_42('10009', 'Gabriela Pires', '8635', '2023-04-12', 5, 40);
SELECT * FROM reservas WHERE reserva_id = '10009';



USE `insigt_places`;
DROP procedure IF EXISTS `insigt_places`.`novaAluguel_43`;
DELIMITER $$
USE `insigt_places`$$
CREATE DEFINER=`root`@`localhost` PROCEDURE `novaAluguel_43`
(vAlguel VARCHAR(10), vClienteNome VARCHAR(150), vHospedagem VARCHAR(10), vDataInicio DATE,
vDias INTEGER, vPrecoUnitario DECIMAL(10,2))
BEGIN
	DECLARE vCliente VARCHAR(150);
    DECLARE vNumCliente INTEGER;
	DECLARE vDataFinal DATE;
    DECLARE vPrecoTotal DECIMAL(10,2);
    DECLARE vMensagem VARCHAR(100);
    DECLARE EXIT HANDLER FOR 1452
    BEGIN
		SET vMensagem = 'Problema de chave estrangeira associado a alguma entidade da base.';
        SELECT vMensagem;
    END;
    
    SET vNumCliente = (SELECT COUNT(*) FROM clientes WHERE nome = vClienteNome);
    CASE 
    WHEN vNumCliente = 0 THEN
		SET vMensagem = 'Este cliente não pode ser usado para incluir o aluguel porque não existe.';
		SELECT vMensagem;
	WHEN vNumCliente = 1 THEN
			-- SET vDias = (SELECT DATEDIFF (vDataFinal, vDataInicio));
            -- SET vDataFinal = (SELECT vDataInicio + INTERVAL vDias DAY);
            
           
            CALL calculaDataFinal_43 (vDataInicio, vDataFinal, vDias);
            
			SET vPrecoTotal = vDias * vPrecoUnitario;
    
			SELECT cliente_id INTO vCliente FROM clientes WHERE nome = vClienteNome;
    
			INSERT INTO reservas VALUE (vAlguel, vCliente, vHospedagem, vDataInicio,
			vDataFinal, vPrecoTotal);
			SET vMensagem = 'Aluguel incluido na base com sucesso.';
			SELECT vMensagem;
	WHEN vNumCliente > 1 THEN
       SET vMensagem = 'Este cliente não pode ser usado para incluir o aluguel porque não existe.';
		SELECT vMensagem; 
	END CASE;
        
END$$
DELIMITER ;


CALL novaAluguel_43('10011', 'Lívia Fogaça', '8635', '2023-04-20', 10, 40);
SELECT * FROM reservas WHERE reserva_id = '10011';







USE `insigt_places`;
DROP procedure IF EXISTS `insigt_places`.`novaAluguel_44`;
DELIMITER $$
USE `insigt_places`$$
CREATE DEFINER=`root`@`localhost` PROCEDURE `novaAluguel_44`
( vClienteNome VARCHAR(150), vHospedagem VARCHAR(10), vDataInicio DATE,
vDias INTEGER, vPrecoUnitario DECIMAL(10,2))
BEGIN
	DECLARE	vReserva VARCHAR(10);
	DECLARE vCliente VARCHAR(150);
    DECLARE vNumCliente INTEGER;
	DECLARE vDataFinal DATE;
    DECLARE vPrecoTotal DECIMAL(10,2);
    DECLARE vMensagem VARCHAR(100);
    DECLARE EXIT HANDLER FOR 1452
    BEGIN
		SET vMensagem = 'Problema de chave estrangeira associado a alguma entidade da base.';
        SELECT vMensagem;
    END;
    
    SET vNumCliente = (SELECT COUNT(*) FROM clientes WHERE nome = vClienteNome);
    CASE 
    WHEN vNumCliente = 0 THEN
		SET vMensagem = 'Este cliente não pode ser usado para incluir o aluguel porque não existe.';
		SELECT vMensagem;
	WHEN vNumCliente = 1 THEN
			
            SELECT CAST(MAX(CAST(reserva_id AS UNSIGNED)) + 1 AS CHAR) INTO vReserva FROM reservas;
        
           
            CALL calculaDataFinal_43 (vDataInicio, vDataFinal, vDias);
            
			SET vPrecoTotal = vDias * vPrecoUnitario;
    
			SELECT cliente_id INTO vCliente FROM clientes WHERE nome = vClienteNome;
    
			INSERT INTO reservas VALUE (vReserva, vCliente, vHospedagem, vDataInicio,
			vDataFinal, vPrecoTotal);
			SET vMensagem = CONCAT('Aluguel incluido na base com sucesso. - ID' , vReserva);
			SELECT vMensagem;
	WHEN vNumCliente > 1 THEN
       SET vMensagem = 'Este cliente não pode ser usado para incluir o aluguel porque não existe.';
		SELECT vMensagem; 
	END CASE;
        
END$$
DELIMITER ;

DELETE FROM reservas WHERE reserva_id = '10019';
CALL novaAluguel_44('Lívia Fogaça', '8635', '2023-05-15', 5, 45);
SELECT * FROM reservas WHERE reserva_id = '10019';



-- temp_nomes (nome)

DROP TEMPORARY TABLE IF EXISTS temp_nomes;

CREATE TEMPORARY TABLE temp_nomes (nome VARCHAR(255));

CALL inclui_usuarios_lista_52('Luana Moura,Enrico Correia,Paulo Vieira,Marina Nunes');

SELECT * FROM temp_nomes;





DROP TEMPORARY TABLE IF EXISTS temp_nomes;

CREATE TEMPORARY TABLE temp_nomes (nome VARCHAR(255));

CALL inclui_usuarios_lista_52('Luana,Enrico,Marina');

SELECT * FROM temp_nomes;

CALL looping_cursor_54();




USE `insigt_places`;
DROP procedure IF EXISTS `insigt_places`.`novosAlugueis_55`;
;

DELIMITER $$
USE `insigt_places`$$
CREATE DEFINER=`root`@`localhost` PROCEDURE `novosAlugueis_55`(lista VARCHAR(255), vHospedagem VARCHAR(10), vDataInicio DATE,
vDias INTEGER, vPrecoUnitario DECIMAL(10,2))
BEGIN
	DECLARE vClienteNome VARCHAR(150);
	DECLARE fimCursor INTEGER DEFAULT 0;
    DECLARE vnome VARCHAR(255);
    DECLARE cursor1 CURSOR FOR SELECT nome FROM temp_nomes;
    DECLARE CONTINUE HANDLER FOR NOT FOUND SET fimCursor = 1;
    DROP TEMPORARY TABLE IF EXISTS temp_nomes;
	CREATE TEMPORARY TABLE temp_nomes (nome VARCHAR(255));
    CALL inclui_usuarios_lista_52(lista);
    OPEN cursor1;
    FETCH cursor1 INTO vnome;
    WHILE fimCursor= 0 DO
        SET vClienteNome = vnome;
        CALL novaAluguel_44 (vClienteNome,vHospedagem, vDataInicio, vDias, vPrecoUnitario);
		FETCH cursor1 INTO vnome;
    END WHILE;
    CLOSE cursor1;
    DROP TEMPORARY TABLE IF EXISTS temp_nomes;
END$$

DELIMITER ;
;

CALL novosAlugueis_55('Gabriel Carvalho,Erick Olivieira,Cataruba Correia,Lorena Jesus',
 '8635', '2023-06-03', 7,45);

SELECT * FROM reservas WHERE reserva_id IN ('10021', '10020');



