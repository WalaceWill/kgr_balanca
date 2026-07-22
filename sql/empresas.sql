CREATE TABLE empresas (
	id serial PRIMARY KEY,
	cnpj char(14) NOT NULL UNIQUE CHECK (cnpj ~ '^[0-9]+$'),
	razão_social varchar(127) NOT NULL,
	nome_fantasia varchar(127) UNIQUE NOT NULL
);

----------------------------------

INSERT INTO empresas (cnpj, razão_social, nome_fantasia)
VALUES (
	-- cnpj
	'68067446001068',

	-- razão_social
	'Epiroc Brasil Comercialização de Produtos e Serviços para Mineração e Construção LTDA',

	-- nome_fantasia
	'Epiroc'
);