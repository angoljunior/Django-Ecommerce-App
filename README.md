# Django E‑Commerce

A production‑ready Django e‑commerce web application with user accounts, cart & checkout, orders, payments, and an admin dashboard. This README covers setup, configuration, and deployment.

## 🔎 Overview
- **App type:** Full‑stack Django (Django Templates or Django REST + React frontend — pick what applies)
- **Database:** PostgreSQL (dev can start with SQLite)
- **Cache/Queue (optional):** Redis + Celery for async tasks (emails, invoices)
- **Payments (choose one or more):** Stripe, Paystack, Flutterwave, PayPal
- **Auth:** Django Auth (email/password), social auth (optional)
- **Media/Static:** Cloud storage (S3/Cloudflare R2) for media; WhiteNoise for static in production
- **Deploy targets:** Railway, Render, Fly.io, Docker, or VPS

## ✨ Features
- User registration, login, password reset
- Product catalog with categories, variants (size/color), and inventory tracking
- Search, filters, and sorting
- Cart, wishlist, and coupon/discount support
- Secure checkout (card/mobile money via provider)
- Orders, invoices, and email notifications
- Admin dashboard: manage products, orders, customers, coupons
- Reviews & ratings (optional)
- REST API endpoints (optional) for SPA/mobile
- GDPR‑friendly cookie banner (optional)

## 🧱 Tech Stack
- **Backend:** Django, Django REST Framework (if using API), Celery (optional)
- **DB:** PostgreSQL (prod), SQLite (dev)
- **Cache/Broker:** Redis (optional)
- **Frontend:** Django templates / TailwindCSS (or React if using API)
- **Static:** WhiteNoise (prod), collectstatic
- **Payments:** Stripe / Paystack / Flutterwave / PayPal
- **Testing:** pytest / Django test framework
- **Linting/Formatting:** ruff, black, isort, pre‑commit

## 📁 Project Structure (example)
```
project_root/
├─ manage.py
├─ .env.example
├─ requirements.txt
├─ Procfile
├─ README.md
├─ compose/ (docker/compose files)
├─ frontend/ (if using React or other SPA)
├─ ecommerce/                # Django project settings
│  ├─ settings.py
│  ├─ urls.py
│  ├─ wsgi.py
│  └─ asgi.py
├─ apps/
│  ├─ accounts/
│  ├─ catalog/
│  ├─ cart/
│  ├─ checkout/
│  ├─ orders/
│  ├─ payments/
│  └─ core/
└─ static/ media/ templates/
```

## ✅ Prerequisites
- Python 3.10+
- pip, virtualenv (or pipx/uv/poetry)
- PostgreSQL 14+ (for prod)
- Redis (optional for Celery / caching)
- Git

## ⚙️ Environment Variables
Copy `.env.example` to `.env` and fill in values:

```
# Core
DEBUG=True
SECRET_KEY=change-me
ALLOWED_HOSTS=localhost,127.0.0.1
CSRF_TRUSTED_ORIGINS=http://localhost,http://127.0.0.1

# Database (SQLite for dev or Postgres for prod)
DATABASE_URL=sqlite:///db.sqlite3
# DATABASE_URL=postgres://USER:PASS@HOST:PORT/DBNAME

# Email (for password reset, order receipts)
EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend
# For prod:
# EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
# EMAIL_HOST=smtp.gmail.com
# EMAIL_PORT=587
# EMAIL_HOST_USER=
# EMAIL_HOST_PASSWORD=
# EMAIL_USE_TLS=True
# DEFAULT_FROM_EMAIL="Shop <support@example.com>"
