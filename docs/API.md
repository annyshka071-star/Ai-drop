# API Documentation

FastAPI exposes OpenAPI at `/openapi.json` and Swagger UI at `/docs`.

## Core modules
- `GET /health` returns service health.
- `GET /products` returns catalog products and is the foundation for supplier-backed search, filters, sorting, pagination and recommendations.

Security architecture includes JWT access tokens, OAuth identity providers, RBAC roles, rate limiting, password hashing, 2FA flags and audit logs.
