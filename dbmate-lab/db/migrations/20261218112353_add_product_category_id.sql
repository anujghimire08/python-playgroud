-- migrate:up
ALTER TABLE products
ADD COLUMN category_id BIGINT;

ALTER TABLE products 
ADD CONSTRAINT products_category_id_fkey
FOREIGN KEY (category_id)
REFERENCES categories(id);

-- migrate:down
ALTER TABLE products
DROP CONSTRAINT products_category_id_fkey;

ALTER TABLE products
DROP COLUMN category_id;

