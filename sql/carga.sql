CREATE TABLE cargas (
	id serial PRIMARY KEY,
	movimentação_id integer REFERENCES movimentações(id) NOT NULL,
	resíduo varchar(63) REFERENCES resíduos(nome),
	equipamento varchar(63) REFERENCES tipos_equipamentos(nome),
	quantidade integer NOT NULL,
	unidade char(2) CHECK (unidade = 'kg' OR unidade = 'un') NOT NULL,
	CONSTRAINT carga_info CHECK (
        (resíduo IS NOT NULL AND equipamento IS NULL) OR
        (resíduo IS NULL AND equipamento IS NOT NULL)
	)
);

INSERT INTO cargas (movimentação_id, resíduo, equipamento, quantidade, unidade)
VALUES (
    -- movimentação_id
    8,

    -- resíduo
    null,

    -- equipamento
    null,

    -- quantidade
    null,

    -- unidade
    'kg'
);

----------------------------------

--CREATE OR REPLACE FUNCTION checkar_quantidade()
--RETURNS TRIGGER AS $$
--DECLARE
--    resultado integer;
--BEGIN
--    IF NEW.pesagem_id IS NOT NULL THEN
--        SELECT p.pb - p.tara INTO resultado
--        FROM pesagens AS p
--        WHERE p.id = NEW.pesagem_id;
--
--        IF resultado IS NULL THEN
--            RAISE EXCEPTION 'Não foi possível calcular quantidade: pb ou t nulos';
--        END IF;
--
--        NEW.quantidade := resultado;
--    ELSIF NEW.quantidade IS NULL THEN
--        RAISE EXCEPTION 'Quantidade deve ser preenchida manualmente quando pesagem_id for nulo';
--    END IF;
--
--    RETURN NEW;
--END;
--$$ LANGUAGE plpgsql;

----------------------------------

--CREATE TRIGGER trg_calcular_quantidade
--BEFORE INSERT OR UPDATE ON carga
--FOR EACH ROW
--EXECUTE FUNCTION checkar_quantidade();

__________________________________

--SELECT pg_get_functiondef(oid)
--FROM pg_proc
--WHERE proname = 'checkar_quantidade';

__________________________________

CREATE OR REPLACE FUNCTION preencher_campos_com_pesagem()
RETURNS trigger AS $$
DECLARE
  peso_bruto INTEGER;
  nova_tara INTEGER;
  resíduo_pesagem VARCHAR;
BEGIN
  IF NEW.pesagem_id IS NOT NULL THEN
    SELECT pb, tara, resíduo INTO peso_bruto, nova_tara, resíduo_pesagem
    FROM pesagens
    WHERE id = NEW.pesagem_id;

    -- Calcular e atribuir a quantidade
    IF peso_bruto IS NOT NULL AND nova_tara IS NOT NULL THEN
      NEW.quantidade := peso_bruto - nova_tara;
    ELSE
      RAISE EXCEPTION 'Não foi possível calcular a quantidade: pb ou tara ausente na pesagem %', NEW.pesagem_id;
    END IF;

    -- Preencher o resíduo
    IF resíduo_pesagem IS NOT NULL THEN
      NEW."resíduo" := resíduo_pesagem;
    ELSE
      RAISE EXCEPTION 'O resíduo não está definido na pesagem %', NEW.pesagem_id;
    END IF;

    -- Definir unidade como kg
    NEW.unidade := 'kg';
  END IF;

  RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER preencher_dados_de_pesagem
BEFORE INSERT OR UPDATE ON cargas
FOR EACH ROW
EXECUTE FUNCTION preencher_campos_com_pesagem();

SELECT 
  p.cliente, 
  c.resíduo, 
  SUM(c.quantidade) AS total_quantidade
FROM 
  cargas c
JOIN 
  pesagens p ON c.pesagem_id = p.id
GROUP BY 
  p.cliente, c.resíduo
ORDER BY 
  p.cliente, c.resíduo;