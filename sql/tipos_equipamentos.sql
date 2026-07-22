CREATE TABLE tipos_equipamentos (
	id serial PRIMARY KEY,
	nome varchar(63) UNIQUE NOT NULL
);

INSERT INTO tipos_equipamentos (nome)
VALUES (
	-- nome
	'Tambor Metálico'
);