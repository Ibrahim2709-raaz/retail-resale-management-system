# Retail Resale Management System

A full-stack retail management platform being developed for a real clothing resale business.
## Project Status

**Current Phase:** Implementation  
**Current Step:** Stage 4.2 — Authentication & Users

### Completed

- Project initialization
- Requirements engineering
- System modeling
- Technical design
- Stage 4.1 — Project Foundation

### Implementation Foundation Completed

- FastAPI backend scaffold
- React + TypeScript + Vite frontend scaffold
- PostgreSQL development database
- Docker Compose setup
- SQLAlchemy database connectivity
- Alembic migration framework
- Environment configuration
- Backend linting and tests
- Frontend linting and production build checks
- GitHub Actions CI
- User model and migration
- Password hashing
- First-administrator command (`python -m app.commands.create_admin`, run in `backend`)

### Next

- Session-based authentication
- Administrator and employee authorization
- Authentication tests
## Problem

The business currently manages purchasing, inventory, customers, credit sales, payments, deliveries, expenses, and sales records through a combination of spreadsheets, handwritten records, and WhatsApp.

This creates several challenges:

- limited visibility into inventory;
- difficult tracking of customer credit and outstanding balances;
- inconsistent profit and cost tracking;
- fragmented customer and sales history;
- manual delivery tracking;
- limited reporting and analytics;
- difficulty scaling the business.

The goal of RRMS is to consolidate these operations into a centralized software platform and later support a customer-facing online storefront.

---

## Core Business Areas

RRMS is designed to support:

- Purchasing
- Product management
- Inventory management
- Customers
- Reservations
- Sales
- Payments
- Customer credit and outstanding balances
- Deliveries
- Returns
- Exchanges
- Expenses
- Receipts
- Reporting and analytics
- Notifications
- User management

A customer-facing storefront is part of the longer-term product vision.

---

## Project Approach

The project is being developed using a structured software-development lifecycle rather than immediately beginning implementation.

The current process includes:

1. Project initialization
2. Requirements engineering
3. System modeling
4. Technical design
5. Implementation
6. Testing
7. Deployment
8. Maintenance and future improvements

Requirements and system behavior are documented before database, backend, and frontend implementation begins.

---

## Documentation

Project documentation is maintained in the `/docs` directory.

### Project Documentation

Located in:

```text
docs/project/