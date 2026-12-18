-- migrate:up
CREATE INDEX idx_products_price
ON products(price)


-- migrate:down

DROP INDEX idx_product_price
