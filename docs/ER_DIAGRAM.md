# ER Diagram

```mermaid
erDiagram
  users ||--o{ orders : places
  suppliers ||--o{ products : provides
  products }o--o{ orders : purchased
  users { uuid id text email text role boolean two_factor_enabled }
  suppliers { uuid id text name text api_type text credentials_ref boolean active }
  products { uuid id uuid supplier_id text slug text title numeric price integer stock jsonb metadata }
  orders { uuid id uuid user_id text status text currency numeric total jsonb delivery jsonb payment }
```
