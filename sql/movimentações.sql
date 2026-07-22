CREATE TABLE movimentações (
	id serial PRIMARY KEY,
	data date NOT NULL,
	origem varchar(127) REFERENCES empresas(nome_fantasia) NOT NULL,
	transporte varchar(127) REFERENCES empresas(nome_fantasia) NOT NULL,
	placa char(7) REFERENCES veículos(placa),
	motorista varchar(63) REFERENCES motoristas(abreviação),
	destino varchar(127) REFERENCES empresas(nome_fantasia) NOT NULL
);

INSERT INTO movimentações (data, origem, transporte, placa, motorista, destino)
VALUES (
	-- data
	DEFAULT,

	-- origem
	'Geominas',

	-- trasporte
	'KGR - Base Matriz',

	-- placa
	'NSZ4472',

	-- motorista,
	'José R. Souza',

	-- destino
	'KGR - Pátio 2'
);

SELECT m.id as mov_id, m.data, m.origem, m.transporte, m.placa, m.motorista, m.destino,
c.id AS carg_id, c.resíduo , c.equipamento AS equip, c.pesagem_id AS pes_id, c.quantidade AS qtd, c.unidade AS un
FROM movimentações AS m
LEFT OUTER JOIN cargas AS c ON  m.id = c.movimentação_id
LEFT OUTER JOIN cargas AS c

