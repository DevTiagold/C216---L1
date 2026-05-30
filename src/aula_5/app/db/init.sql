DROP TABLE IF EXISTS alunos;
DROP TABLE IF EXISTS curso_sequencias;

CREATE TABLE curso_sequencias (
    curso VARCHAR(10) PRIMARY KEY,
    proxima_matricula INTEGER NOT NULL DEFAULT 1
);

INSERT INTO curso_sequencias (curso, proxima_matricula) VALUES
('GES', 1),
('GEC', 1);

CREATE TABLE alunos (
    id VARCHAR(20) PRIMARY KEY,
    nome TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE,
    curso VARCHAR(10) NOT NULL REFERENCES curso_sequencias(curso),
    matricula INTEGER NOT NULL,
    UNIQUE (curso, matricula)
);
