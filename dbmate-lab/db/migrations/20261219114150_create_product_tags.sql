-- migrate:up
CREATE TABLE product_tags(
  product_id BIGINT NOT NULL,
  tag_id BIGINT NOT NULL,

  PRIMARY KEY (product_id, tag_id),

  FOREIGN KEY (product_id) REFERENCES products(id),
  FOREIGN KEY (tag_id) REFERENCES tags(id)
);


-- migrate:down 
DROP TABLE product_tags;
