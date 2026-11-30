# Sixar — Project Roadmap

## 1. Product Vision

Sixar is an open-source, modular, multi-tenant platform combining three major capabilities:

1. **Marketplace:** A shared platform where customers can discover businesses, explore products and services, and publish requests for goods or services.
2. **Business Management Platform:** A workspace where businesses manage their profiles, products, services, modules, and operations.
3. **Customer Relationship Platform (CRM):** A centralized customer identity and interaction system that connects customers with multiple businesses.

Sixar aims to provide a unified ecosystem in which businesses manage their operations while customers discover businesses, publish their needs, receive offers, and maintain their interactions through a central platform identity.

The Marketplace supports two complementary workflows:

- **Traditional Marketplace:** Customers discover businesses, products, and services.
- **Reverse Marketplace:** Customers publish requests for goods or services, relevant businesses submit offers, and customers compare and select an offer.

## 2. Project Principles

- Every development phase must have a clear and verifiable deliverable.
- Avoid implementing features before they are required.
- Keep domain logic independent of infrastructure and user interfaces.
- PostgreSQL is the primary database.
- Critical data integrity rules must be enforced at the database level when applicable.
- Platform-wide data must be separated from tenant-specific data.
- Multi-tenant isolation is a fundamental architectural requirement.
- Modularity must improve maintainability rather than introduce unnecessary complexity.
- Every completed feature must have appropriate tests and acceptance criteria.
- The initial market is Iran, but the architecture must support future international expansion.
- Customer requests must be distributed only to relevant and eligible businesses.
- Customer privacy and data minimization must be considered throughout the platform.

## 3. Development Phases

### Phase 0 — Planning and Architecture

**Status:** Completed

**Objective:** Establish a clear product scope, development strategy, and architectural foundation.

Scope:

- Define the product vision.
- Define the development roadmap.
- Identify the initial MVP scope.
- Document architectural principles.
- Record important architectural decisions.
- Establish development and completion criteria.

Deliverables:

- `PROJECT_ROADMAP.md`
- `ARCHITECTURE_DECISIONS.md`
- An agreed MVP scope.
- An agreed initial development plan.

Acceptance criteria:

- The project vision and boundaries are documented.
- Development phases have clear objectives and deliverables.
- Major architectural decisions are documented.
- The next implementation phase is clearly defined.

### Phase 1 — Core Domain

**Status:** In Progress

**Objective:** Build the fundamental domain models and business rules.

Scope:

- User
- Business
- BusinessCategory
- BusinessType
- BusinessTypeSuggestion
- Domain exceptions
- Domain validation
- Entity identifiers and activation states
- Business and BusinessType relationships

Important rules:

- Business categories and types are managed by the platform.
- Business managers can only select approved business types.
- Business type suggestions must be reviewed before becoming official types.
- Changing an approved business type requires a review process.
- Deactivated categories and types must not invalidate historical business records.
- A business must reference a valid BusinessType.
- User identity must remain independent of business membership and authorization.

Deliverable:

A tested and infrastructure-independent core domain.

Acceptance criteria:

- Required domain models are implemented.
- Domain validation rules are enforced.
- Relationships and lifecycle rules are defined.
- Unit tests cover valid and invalid domain behavior.
- No database or API dependency is required by the domain models.

### Phase 2 — Data Persistence

**Status:** Planned

**Objective:** Persist domain data reliably.

Scope:

- PostgreSQL integration
- Database schema design
- Database migrations
- Essential repositories
- Primary and foreign key constraints
- Unique constraints
- Transactions
- Persistence error handling

Deliverable:

Core domain entities can be stored, retrieved, and managed through PostgreSQL.

Acceptance criteria:

- Database schema matches the domain requirements.
- Unique constraints are enforced by PostgreSQL.
- Referential integrity is maintained.
- Database migrations are reproducible.
- Persistence operations are tested.

### Phase 3 — Identity, Authentication, and Membership

**Status:** Planned

**Objective:** Establish user identity and access management.

Scope:

- Centralized user identity
- Registration and login
- Phone verification and OTP workflows
- Optional email verification
- Password-based authentication
- Session or token management
- BusinessMembership
- Roles and permissions
- Multiple business memberships per user

Deliverable:

Users can authenticate and participate in multiple businesses with appropriate roles and permissions.

### Phase 4 — Business Management

**Status:** Planned

**Objective:** Enable businesses to manage their profiles and operations.

Scope:

- Business creation and management
- Business profiles
- Contact information and addresses
- Service areas and geographic coverage
- Products and services
- Business activation and status management
- Business-specific settings

Deliverable:

Business managers can create and manage their businesses and their offerings.

### Phase 5 — Modular Business System

**Status:** Planned

**Objective:** Provide configurable capabilities based on business requirements.

Scope:

- Platform-defined modules
- Default modules based on BusinessType
- Additional module activation
- Module compatibility validation
- Conflict detection
- Module configuration
- Module requests

Deliverable:

Each business can use a compatible set of modules appropriate to its operations.

### Phase 6 — Marketplace

**Status:** Planned

**Objective:** Enable customers to discover businesses and exchange offers with relevant businesses.

Scope:

**Traditional Marketplace:**

- Public business listings
- Search and filtering
- Business categories and types
- Product and service discovery
- Location-based discovery
- Matching customers with businesses whose service areas cover their locations
- Direct business links

**Reverse Marketplace:**

- Customer requests for goods and services
- Request publication and management
- Matching requests with relevant businesses
- Eligibility and geographic coverage checks
- Targeted request distribution
- Business offer submission
- Offer comparison
- Customer offer selection

Deliverable:

Customers can discover relevant businesses and publish requests that eligible businesses can respond to with offers.

Acceptance criteria:

- Customers can discover businesses and their offerings.
- Customers can publish requests for goods and services.
- Requests are matched with relevant eligible businesses.
- Businesses can submit offers against matching requests.
- Customers can compare and select offers.
- Customer privacy is maintained throughout the process.

### Phase 7 — Customer Relationship Management

**Status:** Planned

**Objective:** Manage customer interactions across businesses.

Scope:

- Centralized customer identity
- Interaction history
- Customer request history
- Notifications and communications
- Business-specific customer relationships
- Service history
- Optional loyalty capabilities

Deliverable:

Customers and businesses can manage their interactions through a unified platform.

### Phase 8 — Business Workflows and Operations

**Status:** Planned

**Objective:** Support real service delivery and transaction workflows.

Scope:

- Service requests and orders
- Request lifecycle management
- Business offer lifecycle management
- Offer selection and confirmation
- Scheduling and reservations where applicable
- Service fulfillment tracking
- Operational notifications
- Business-specific workflows
- Request and offer expiration
- Cancellation and closure rules

Deliverable:

Customers and businesses can manage requests, offers, and service fulfillment through controlled workflows.

### Phase 9 — Payments and Monetization

**Status:** Planned

**Objective:** Introduce financial operations and platform monetization.

Scope:

- Payment integration
- Payment providers suitable for the target market
- Transaction management
- Payment verification and refunds
- Platform pricing
- Paid features and subscriptions
- Business settlements where applicable

Deliverable:

Secure and traceable financial transactions.

### Phase 10 — Production Readiness and Scalability

**Status:** Planned

**Objective:** Prepare Sixar for reliable production deployment and growth.

Scope:

- Security review
- Tenant isolation verification
- Logging and monitoring
- Backup and recovery
- Performance optimization
- Integration and load testing
- Deployment automation
- CI/CD
- Operational documentation

Deliverable:

A deployable, maintainable, and production-ready platform.

## 4. Cross-Phase Requirements

The following requirements must be considered throughout development:

- Persian and English localization.
- User-level language preferences.
- Persian calendar support in localized interfaces.
- Configurable time zones and date formats.
- Support for the target market's phone number formats.
- Configurable currencies and monetary units.
- Geographic data suitable for Iran and future international markets.
- Secure multi-tenant data isolation.
- Data minimization and privacy-aware location handling.
- Separation of platform-managed and business-managed data.
- Secure handling of customer requests and business offers.
- Targeted notifications and communication.
- Traceable request and offer state transitions.

## 5. MVP Scope

The first usable release must demonstrate complete and practical business and customer workflows.

Initial MVP workflows:

**Business workflow:**

1. A business manager registers.
2. The manager creates a business.
3. The manager selects an approved business type.
4. The manager configures the business profile and services.
5. The business becomes discoverable in the Marketplace.
6. The business receives and manages customer requests.

**Customer discovery workflow:**

1. A customer discovers a business.
2. The customer explores its products or services.
3. The customer submits a service request.
4. The business receives and manages the request.

**Reverse Marketplace workflow:**

1. A customer publishes a request for a good or service.
2. Sixar identifies relevant and eligible businesses.
3. Matching businesses receive request notifications.
4. Businesses submit offers.
5. The customer compares available offers.
6. The customer selects an offer.
7. The request proceeds through its defined fulfillment workflow.

Advanced loyalty systems, complex analytics, extensive automation, and numerous specialized modules are not part of the initial MVP unless validated by actual product requirements.

## 6. Progress Management

Each phase must track:

- Objectives
- Scope
- Architectural decisions
- Implementation tasks
- Acceptance criteria
- Tests
- Deliverables
- Current status

Allowed statuses:

- Planned
- In Progress
- Blocked
- Completed

A phase is not considered complete merely because its code has been written. Its deliverables must be implemented, tested, and documented.

## 7. Current Project Status

The planning and architecture groundwork has been completed.

Existing groundwork includes:

- Initial User domain model
- Initial Business domain model
- Basic domain validation
- Domain exceptions
- Basic localization support
- Python package structure
- Initial automated tests

Current phase: **Phase 1 — Core Domain**

Current focus: Completing the User domain model and its validation rules.

Planned Phase 1 sequence:

1. Complete User and its validation requirements.
2. Implement BusinessCategory.
3. Implement BusinessType.
4. Implement BusinessTypeSuggestion.
5. Integrate Business with the relevant category and type relationships.
6. Complete domain-level tests and acceptance criteria.

Database persistence, authentication infrastructure, notification delivery, and application interfaces will be implemented in their designated future phases.

---

**Sixar — One Platform, Multiple Businesses, Connected Customers.**
