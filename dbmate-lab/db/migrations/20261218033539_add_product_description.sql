-- migrate:up
ALTER TABLE products
ADD COLUMN description TEXT;


-- migrate:down
ALTER TABLE products
DROP COLUMN description;

