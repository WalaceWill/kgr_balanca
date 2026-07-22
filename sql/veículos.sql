CREATE TABLE testes (
	id serial PRIMARY KEY,
	placa char(7) NOT NULL,
	tipo varchar(31) REFERENCES tipos_veículos(nome) NOT NULL,
	tara integer,
	tag varchar(15),
	dono varchar(127)
);

----------------------------------

INSERT INTO veículos (placa, tipo, tara, dono)
VALUES (
	-- placa
	'RWT4E53',

	-- tipo
	'Caminhão Roll on/off',
	
	-- tara
	null,

	-- dono
	'KGR'
);