CREATE TABLE pesagens (
	id serial PRIMARY KEY,
	data date NOT NULL DEFAULT CURRENT_DATE,
	cliente varchar(127) NOT NULL REFERENCES empresas(nome_fantasia),
	motorista varchar(50) REFERENCES motoristas(abreviação),
	placa char(7) REFERENCES veículos(placa),	
	responsável varchar(63),
	resíduo varchar(63) NOT NULL REFERENCES resíduos(nome),
	pb integer NOT NULL,
	tara integer,
	mtr char(12) CHECK (mtr ~ '^[0-9]{12}$'),
	os smallint,
	entrada boolean NOT NULL,
	pesagens varchar(63)
);

----------------------------------

ALTER TABLE pesagens
ADD CONSTRAINT fk_cliente
FOREIGN KEY (cliente)
REFERENCES empresas(nome_fantasia)
ON UPDATE CASCADE;

----------------------------------

CREATE VIEW resumo AS SELECT
id,
data, 
cliente,
resíduo,
pb-tara AS pl,
entrada
FROM pesagens
ORDER BY data, id;

-------------------------------

INSERT INTO pesagens (data, cliente, motorista, placa, responsável, resíduo, pb, tara, mtr, os, entrada)
VALUES (
	-- data
	DEFAULT,

	-- cliente
	'Plangecon',

	-- motorista
	'José R. Souza',

	-- placa
	'NSZ4472',

	-- responsável
	'Willian W. V. Oliveira',

	-- resíduo
	'Plástico',

	-- pb
	9820,

	-- tara
	9780,

	-- mtr
	null,

	-- os
	null,

	-- entrada
	true
);

pg_dump -U postgres -h localhost -F c -b -v -f "kgr.dump" kgr

SELECT id,
    data,
    cliente,
    motorista,
    placa,
	adição,
    resíduo,
    pb,
    tara,
    mtr,
    os,
	entrada
FROM pesagens
ORDER BY id;