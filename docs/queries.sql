SELECT *
FROM pets
WHERE owner_id = 1;

SELECT *
FROM pets
WHERE status = 'available';

SELECT *
FROM pets
WHERE name ILIKE '%ba%';

SELECT *
FROM pets
ORDER BY created_at DESC, id DESC
LIMIT 5;

SELECT status, COUNT(*) AS pet_count
FROM pets
GROUP BY status;

SELECT p.id, p.name AS pet_name, p.status, o.name AS owner_name
FROM pets AS p
JOIN owners AS o ON o.id = p.owner_id
ORDER BY p.id;

UPDATE pets
SET status = 'sold'
WHERE id = 5;

SELECT COUNT(*) AS count_before
FROM pets
WHERE id = 10;

DELETE FROM pets
WHERE id = 10;

SELECT COUNT(*) AS count_before
FROM pets
WHERE id = 10;