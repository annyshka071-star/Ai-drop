# Deployment Guide

1. Set production secrets: `JWT_SECRET`, database credentials, payment keys, OAuth keys, SMTP credentials and supplier API keys.
2. Build containers with `docker compose build`.
3. Run migrations from `apps/api/app/models/schema.sql` or your migration service.
4. Start the stack behind TLS-enabled Nginx or a cloud load balancer.
5. Configure analytics pixels, sitemap submission and transactional email domains.

The included Compose stack provisions Next.js, FastAPI, PostgreSQL, Redis and Nginx for production-like deployment.
