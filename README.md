# SIXAR

**SIXAR** is an Iran-first, modular, multi-tenant platform that brings together a marketplace, business management, and customer relationship capabilities in one unified ecosystem.

The platform connects customers and businesses through a shared identity system, enabling customers to discover businesses, products, and services, while allowing businesses to manage their profiles, operations, and customer interactions.

SIXAR is designed to support both traditional marketplace experiences and customer-initiated requests, creating a two-sided environment where businesses can offer products and services and customers can actively request what they need.

## Overview

SIXAR is built around three complementary capabilities:

- **Marketplace:** Customers can discover businesses, products, and services through a unified marketplace.
- **Business Management:** Businesses can establish their presence, manage their information, and progressively use business-specific modules.
- **Customer Relationship Platform:** A centralized customer identity and interaction history enables consistent communication and engagement across businesses.

The platform follows a modular and multi-tenant architecture, allowing multiple businesses to operate independently while sharing the same platform infrastructure.

## Core Concepts

### 1. Traditional Marketplace

Customers can explore the marketplace to find businesses, products, and services.

Planned capabilities include:

- Business discovery and search.
- Product and service discovery.
- Location-based discovery.
- Public business profiles.
- Access to business-specific environments.

### 2. Reverse Marketplace

SIXAR also supports a customer-initiated marketplace model.

Instead of only searching for existing offers, customers can publish requests describing the products or services they need.

The platform can then:

- Match requests with relevant and eligible businesses.
- Notify only businesses that meet the request's targeting criteria.
- Allow businesses to submit offers.
- Enable customers to compare offers and select their preferred option.

The reverse marketplace is designed from the outset to support both goods and services.

### 3. Business Management

Each business operates within its own environment.

Planned capabilities include:

- Business registration and approval.
- Business profiles and information management.
- Business types and categories.
- Modular business functionality.
- Business-specific settings and operations.

Available modules can be determined by the business type, while additional modules can be enabled as the platform evolves.

### 4. Centralized Customer Identity

A customer has one platform-level identity that can be used across multiple businesses.

This separates personal identity from business membership and permissions.

A user may participate in multiple businesses with different roles and permissions in each one.

### 5. Customer Relationship Management

SIXAR aims to provide a unified foundation for managing customer relationships across the platform.

Planned capabilities include:

- Customer interaction history.
- Requests and offers tracking.
- Notifications.
- Customer engagement and loyalty features.
- Business-specific customer relationships.

## Architecture Principles

The project follows several architectural principles:

- **Modularity:** Business capabilities are organized into independent modules.
- **Multi-tenancy:** Multiple businesses operate independently within a shared platform.
- **Separation of Concerns:** User identity, business membership, permissions, and business data remain separate.
- **Domain Independence:** Core business rules should not depend on a specific database or framework.
- **Extensibility:** New business types, categories, and modules can be introduced without redesigning the entire platform.
- **Localization:** Persian and English are supported as initial platform languages.
- **Privacy Awareness:** Customer information and location data must be handled with appropriate access controls and permissions.

## Current Implementation

The project is currently focused on building its core domain foundation.

Implemented components include:

- Initial User domain model.
- Business domain model.
- Business category and category code foundations.
- Domain exception structure.
- Persian and English localization infrastructure.
- Iranian mobile phone number validation.
- Automated tests for implemented domain components.

Phone number validation uses the `phonenumbers` library and accepts valid Iranian mobile numbers in E.164 format.

The marketplace, business management workflows, reverse marketplace, and CRM capabilities are part of the planned product roadmap and are not yet fully implemented.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12+ | Core development language |
| phonenumbers | International phone number parsing and validation |
| pytest | Automated testing |
| Ruff | Linting and code formatting |
| PostgreSQL | Planned primary database |

The architecture is designed to keep the domain layer independent of infrastructure-specific implementations.

## Project Structure

```text
SIXAR/
├── docs/
│   ├── ARCHITECTURE_DECISIONS.md
│   └── PROJECT_ROADMAP.md
├── src/
│   └── sixar/
│       ├── exceptions/
│       │   └── domain.py
│       ├── localization/
│       ├── validators/
│       │   └── phone.py
│       ├── business.py
│       └── user.py
├── tests/
│   ├── test_domain.py
│   ├── test_phone_validator.py
│   └── test_user.py
├── pyproject.toml
└── README.md
```

The project structure will evolve as additional domain components, repositories, services, and infrastructure layers are introduced.

## Getting Started

### Requirements

- Python 3.12 or newer
- Git

### Clone the Repository

```bash
git clone git@github.com:sidzi-prog/SIXAR.git
cd SIXAR
```

### Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it:

**Linux / macOS**

```bash
source .venv/bin/activate
```

**Windows**

```powershell
.venv\Scripts\activate
```

### Install the Project

```bash
pip install -e .
```

### Run Tests

```bash
pytest
```

### Run Ruff

```bash
ruff check .
```

To format the code:

```bash
ruff format .
```

## Roadmap

SIXAR is being developed in phases to establish a reliable core before introducing larger platform capabilities.

For detailed implementation steps and progress, see [PROJECT_ROADMAP.md](docs/PROJECT_ROADMAP.md).

| Phase | Focus | Status |
|---|---|---|
| Phase 0 | Project foundation and architecture decisions | Completed |
| Phase 1 | Core domain foundation | In Progress |
| Phase 2 | Persistence and repositories | Planned |
| Phase 3 | Authentication and registration | Planned |
| Phase 4 | Business membership and access control | Planned |
| Phase 5 | Business management foundation | Planned |
| Phase 6 | Marketplace and discovery, including Reverse Marketplace | Planned |
| Phase 7 | Customer Relationship Management | Planned |
| Phase 8 | Request and Offer Lifecycle | Planned |
| Phase 9 | Notifications and communication | Planned |
| Phase 10 | Platform integration and expansion | Planned |

The roadmap is subject to refinement as architectural requirements and implementation experience evolve.

## Project Status

**Current Phase:** Phase 1 — Core Domain Foundation

**Test status:** 59 tests passing.

Current development priorities include:

- Strengthening core domain models and validation.
- Establishing consistent domain exceptions.
- Building reusable validation components.
- Maintaining automated test coverage.
- Keeping architecture decisions and project documentation aligned with implementation.

## Architecture Decisions

Important architectural decisions are documented separately to preserve the reasoning behind the project's design.

See [ARCHITECTURE_DECISIONS.md](docs/ARCHITECTURE_DECISIONS.md).

## License

No open-source license has been specified yet.
