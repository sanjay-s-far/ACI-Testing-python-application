CREATE TABLE orders (
    order_id       VARCHAR2(64) PRIMARY KEY,
    customer_name  VARCHAR2(255) NOT NULL,
    product_code   VARCHAR2(64) NOT NULL,
    quantity       NUMBER(10) DEFAULT 1,
    amount         NUMBER(12, 2) DEFAULT 0,
    status         VARCHAR2(32) DEFAULT 'RECEIVED',
    created_at     TIMESTAMP DEFAULT SYSTIMESTAMP,
    updated_at     TIMESTAMP DEFAULT SYSTIMESTAMP
);
