-- migrate:up
ALTER TABLE products
ALTER COLUMN category_id SET NOT NULL;

-- migrate:down
ALTER TABLE products
ALTER COLUMN category_id DROP NOT NULL;