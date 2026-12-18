-- migrate:up
CREATE INDEX idx_price_stock 
ON products(price,stock);


-- migrate:down
DROP INDEX idx_price_stock;

