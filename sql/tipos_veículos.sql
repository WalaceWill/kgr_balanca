CREATE TABLE tipos_veículos (
    id serial PRIMARY KEY,
    nome varchar(63) UNIQUE NOT NULL
);

INSERT INTO tipos_veículos (nome)
VALUES (
    -- nome
    'Caminhão Prancha'
);