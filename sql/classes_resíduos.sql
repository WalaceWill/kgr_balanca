CREATE TABLE classes_resíduos (
	id serial PRIMARY KEY,
	classe varchar(31) UNIQUE,
	descrição varchar(255) UNIQUE
);

----------------------------------

INSERT INTO classes_resíduos (classe, descrição)
VALUES (
	-- classe
	'II B',

	-- descrição
	'Resíduos não perigosos e inertes, ou seja, não são biodegradáveis, inflamáveis ou solúveis em água.'
);