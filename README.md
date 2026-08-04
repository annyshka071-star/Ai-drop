# AiDrop Commerce

AiDrop Commerce is a production-oriented dropshipping marketplace scaffold built with Next.js App Router, React, TypeScript, Tailwind CSS, FastAPI, PostgreSQL, Redis, Docker, Nginx and GitHub Actions.

## Capabilities

- Premium responsive storefront with glassmorphism, SEO metadata, JSON-LD product schema, sitemap and robots generation.
- Catalog, product detail, cart, checkout, account, admin, legal, FAQ, contacts and blog routes.
- FastAPI backend foundation with OpenAPI/Swagger, CORS, rate-limiting hooks, PostgreSQL schema and Redis-ready configuration.
- Architecture for multi-supplier dropshipping sync, payment adapters, delivery tracking, analytics, email/SMS/push/Telegram notifications and AI merchandising.
- Security-first design for JWT, OAuth, RBAC, 2FA, audit logs, password hashing, SQL injection prevention through ORM-ready boundaries and hardened Nginx headers.

## Local development

```bash
npm install
npm run dev
```

Or run the full stack:

```bash
docker compose up --build
```

Services:

- Web: http://localhost:3000
- API: http://localhost:8000
- API docs: http://localhost:8000/docs

## Project structure

```text
apps/web     Next.js App Router storefront and admin surface
apps/api     FastAPI service and database schema
docs         API, deployment and ER documentation
infra/nginx  Reverse proxy and security headers
```

## Production checklist

- Replace development secrets with managed cloud secrets.
- Configure supplier API credentials for AliExpress, CJ Dropshipping, BigBuy, Syncee, Spocket, SaleHoo, AutoDS, Zendrop, DSers, Printful and Printify.
- Configure Stripe, PayPal, Fondy, WayForPay, LiqPay, Apple Pay, Google Pay and card acquiring providers.
- Configure delivery providers: Nova Poshta, Ukrposhta, Meest, DHL, FedEx and UPS.
- Enable analytics: Google Analytics, GTM, Facebook Pixel, TikTok Pixel, Microsoft Clarity and Hotjar.
