-- migrate:up
ALTER TABLE products
ADD CONSTRAINT products_price_positive
CHECK (price > 0);

ALTER TABLE products
ADD CONSTRAINT products_stock_nonnegative
CHECK (stock >= 0);

-- migrate:down
ALTER TABLE products
DROP CONSTRAINT products_stock_nonnegative;

ALTER TABLE products
DROP CONSTRAINT products_price_positive;