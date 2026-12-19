-- migrate:up
CREATE TABLE product_details (
    product_id BIGINT PRIMARY KEY,
    weight NUMERIC(6,2),
    material TEXT,

    CONSTRAINT product_details_product_fk
    FOREIGN KEY (product_id)
    REFERENCES products(id)
);

-- migrate:down
DROP TABLE product_details;