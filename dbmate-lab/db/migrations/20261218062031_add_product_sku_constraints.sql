-- migrate:up
UPDATE products SET sku = 'SPZ-RKT-001' WHERE id = 1;


ALTER TABLE products
ALTER COLUMN sku SET NOT NULL;

ALTER TABLE products 
ADD CONSTRAINT products_sku_unique UNIQUE (sku)




-- migrate:down

ALTER TABLE products
DROP CONSTRAINT products_sku_unique;

ALTER TABLE products
ALTER COLUMN sku DROP NOT NULL;

