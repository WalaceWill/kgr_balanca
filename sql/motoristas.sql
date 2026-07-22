CREATE TABLE motoristas (
	id serial PRIMARY KEY,
	nome varchar(63),
	abreviação varchar(31)	
);

----------------------------------

INSERT INTO motoristas (nome, abreviação, empresa)
VALUES (
	-- nome
	'Walter Pereira Rodrigues',

	-- abreviação
	'Walter P. Rodrigues',

	-- empresa
	'KGR'
);