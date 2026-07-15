BEGIN;
CREATE TABLE tenants (
  id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  name varchar(200) NOT NULL,
  created_at timestamp with time zone NOT NULL DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE orders (
  id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  tenant_id bigint NOT NULL,
  external_id varchar(128) NOT NULL,
  total_amount numeric(18,2) NOT NULL CHECK (total_amount >= 0),
  created_at timestamp with time zone NOT NULL DEFAULT CURRENT_TIMESTAMP,
  CONSTRAINT fk_orders_tenant FOREIGN KEY (tenant_id) REFERENCES tenants(id),
  CONSTRAINT uq_orders_tenant_external UNIQUE (tenant_id, external_id)
);
CREATE INDEX idx_orders_tenant_created ON orders (tenant_id, created_at DESC);
COMMIT;
