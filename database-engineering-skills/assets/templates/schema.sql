-- Replace placeholders and validate against the selected engine/version.
BEGIN;

CREATE TABLE example_entity (
  id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  external_id varchar(128) NOT NULL,
  created_at timestamp with time zone NOT NULL DEFAULT CURRENT_TIMESTAMP,
  CONSTRAINT uq_example_entity_external_id UNIQUE (external_id)
);

COMMIT;
