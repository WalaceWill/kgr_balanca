CREATE TABLE resíduos (
	id serial PRIMARY KEY,
	nome varchar(63) UNIQUE NOT NULL,
	classe varchar(31) REFERENCES classes_resíduos(classe),
	estado_físico varchar(31) CHECK (estado_físico = 'Sólido' OR estado_físico = 'Líquido'),
	descrição varchar(255) UNIQUE
);

----------------------------------

INSERT INTO resíduos (nome, classe, estado_físico, descrição)
VALUES (
	-- nome
	'Baterias',

	-- classe
	'I',

	-- estado_físico
	'Sólido',

	-- descrição
	'Baterias Automotivas.'
);

ALTER TABLE resíduos
ADD CONSTRAINT fk_resíduos_classe
FOREIGN KEY (classe)
REFERENCES classes_resíduos(classe)
ON UPDATE CASCADE;