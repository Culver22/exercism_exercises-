CREATE TABLE IF NOT EXISTS twofer
(
    input TEXT,
    response TEXT
);

INSERT INTO twofer (input, response)
VALUES
    ('Alice', 'One for Alice, one for me.'),
    ('Bohdan', 'One for Bohdan, one for me.'),
    ('Bob', 'One for Bob, one for me.'),
    ('Zaphod', 'One for Zaphod, one for me.'),
    ('', 'One for you, one for me.');