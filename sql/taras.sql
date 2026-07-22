CREATE TABLE taras (
	id serial PRIMARY KEY,
	placa char(7) NOT NULL,
	peso integer NOT NULL,
	equipamentos varchar(127) NOT NULL
);

----------------------------------

INSERT INTO taras (placa, peso, equipamentos, data)
VALUES (
	-- placa
	'SCA9I45',

	-- peso
	6770,

	-- equipamentos
	'3 pessoas',

	-- data
	DEFAULT	
);

----------------------------------

SELECT AVG(peso) FROM taras WHERE placa = 'RWW7D96' AND equipamentos = '2x Caçamba';