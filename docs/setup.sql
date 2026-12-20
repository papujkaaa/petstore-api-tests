CREATE TYPE pet_status AS ENUM ('available', 'pending', 'sold');

CREATE TABLE owners (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL
);

CREATE TABLE pets (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    status pet_status NOT NULL,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    owner_id INTEGER NOT NULL REFERENCES owners(id)
);

INSERT INTO owners(id, name) VALUES
    (1, 'Ivan'),
    (2, 'Vladimir'),
    (3, 'Natalia'),
    (4, 'Nikita'),
    (5, 'Anna');

INSERT INTO pets(id, name, status, owner_id) VALUES
    (1, 'koshak', 'pending', 1),
    (2, 'kokshka', 'sold', 2),
    (3, 'barry', 'available', 3),
    (4, 'integer', 'sold', 4),
    (5, 'integra', 'available', 5),
    (6, 'shibako', 'available', 3),
    (7, 'viva', 'available', 4),
    (8, 'mirele', 'sold', 1),
    (9, 'coffee', 'pending', 5),
    (10, 'bobby', 'pending', 2);