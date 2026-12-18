-- migrate:up
ALTER TABLE products 
ADD COLUMN  sku TEXT;

-- migrate:down
ALTER TABLE products
DROP COLUMN sku;
