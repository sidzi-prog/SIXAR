# Sixar — Architecture Decision Records

This document records important architectural decisions made during the development of Sixar.

Decisions should be updated when requirements change. Previous decisions must not be silently replaced.

## ADR-001: Product Architecture

**Status:** Accepted

Sixar is a modular, multi-tenant platform combining:

- Marketplace
- Business Management Platform
- Customer Relationship Platform (CRM)

The platform must support both public business discovery and direct access to individual business environments.

The Marketplace must support both customer-initiated discovery and customer-initiated requests for goods and services.

## ADR-002: Multi-Tenant Architecture

**Status:** Accepted

Sixar must support multiple businesses within one platform.

Platform-wide entities and services must be separated from tenant-specific business data.

A user may interact with multiple businesses and hold different roles in each business.

User identity must remain separate from business membership and authorization.

## ADR-003: Centralized User Identity

**Status:** Accepted

A User represents a platform-level identity.

A user must not be modeled as belonging exclusively to one business.

Business-specific membership, roles, and permissions will be handled separately through BusinessMembership.

## ADR-004: Primary Database

**Status:** Accepted

PostgreSQL is the primary database for Sixar.

Database-level constraints must enforce critical data integrity requirements, including:

- Unique identifiers
- Unique business category codes
- Unique business type codes
- Referential integrity
- Required relationships

## ADR-005: Domain Independence

**Status:** Accepted

Core domain models and business rules must remain independent of:

- Database engines
- Web frameworks
- User interfaces
- External service providers

Infrastructure-specific behavior must be implemented outside the domain layer.

## ADR-006: Business Categories and Types

**Status:** Accepted

BusinessCategory and BusinessType are separate platform-managed domain entities.

Each BusinessType belongs to one BusinessCategory.

Business managers can select only officially approved and active business types.

Users may submit BusinessTypeSuggestion requests for review by the platform team.

Changing the type of an already approved business requires a separate review process.

Deactivating a category or type must not delete historical records or invalidate existing business relationships.

## ADR-007: Stable Technical Codes

**Status:** Accepted

Platform-managed categories and types must have stable, unique technical codes.

Codes are independent of localized display names.

Changing a Persian or English display name must not change the technical code.

Code uniqueness must be enforced by PostgreSQL.

The management workflow may suggest codes automatically, but a suggestion is not a guarantee of uniqueness until the database accepts it.

## ADR-008: Localization

**Status:** Accepted

Sixar initially supports:

- Persian (`fa`)
- English (`en`)

Language preference is selected at the User level.

Platform-managed display content must support both languages.

User-provided content does not have to be entered in multiple languages.

Additional translation capabilities may be introduced later if required.

## ADR-009: Internationalization and Initial Market

**Status:** Accepted

Iran is the initial target market, but the architecture must support international expansion.

Country-specific behavior must not be scattered as hardcoded assumptions throughout the codebase.

Phone number formats, currencies, time zones, calendars, and payment providers should be configurable or isolated behind appropriate abstractions when implemented.

## ADR-010: Business Modules

**Status:** Accepted

Business modules are platform-defined capabilities.

Default modules are determined by BusinessType.

Additional modules may be requested by a business manager.

Before activation, the platform must validate compatibility with the business's existing modules.

## ADR-011: Location Privacy

**Status:** Accepted

Location-based discovery may use a customer's current GPS location with explicit permission.

Precise customer location is sensitive runtime data.

It must be collected only when necessary, used only for the relevant feature, and minimized in retention and exposure.

Precise coordinates must not be shared with businesses unless necessary and explicitly authorized.

## ADR-012: Incremental Delivery

**Status:** Accepted

Development must proceed through defined phases with verifiable deliverables.

Future infrastructure and features must not be implemented prematurely.

Each phase must have explicit acceptance criteria and appropriate tests.

The MVP must prioritize a complete, usable business workflow over a large collection of unfinished features.

## ADR-013: Customer-Initiated Requests and Reverse Marketplace

**Status:** Accepted

Sixar's Marketplace must support a customer-initiated request and offer workflow in addition to traditional business discovery.

Customers must be able to publish requests for both goods and services.

Relevant and eligible businesses may receive matching requests and submit offers.

Customers must be able to compare received offers and select one according to their requirements.

Request distribution must be targeted rather than broadcast indiscriminately to all businesses.

Eligibility and matching should consider relevant factors such as:

- Business type and category
- Requested goods or services
- Business service area or geographic coverage
- Business eligibility and operational status
- Request-specific requirements

The design must support future expansion of matching criteria without coupling the core domain to a particular notification or delivery provider.

Customer identity and precise location must be protected throughout the request and offer process.

## ADR-014: Request and Offer Lifecycle

**Status:** Accepted

Customer requests and business offers must have explicit and controlled lifecycle states.

The lifecycle must support, as applicable:

- Request publication
- Request expiration
- Request cancellation
- Business offer submission
- Offer withdrawal or expiration
- Customer offer comparison
- Offer selection
- Request closure

The platform must preserve the history of relevant state transitions.

An offer selected by a customer must retain its agreed terms. A business must not be able to unilaterally change the selected offer's essential conditions.

The detailed state model, transition rules, and validation requirements must be defined during the relevant domain and workflow implementation phases.

Request expiration, repeated-request controls, and anti-spam measures must be considered when implementing the workflow.

---

**Document maintenance:** New architectural decisions should be added as separate numbered records. Changes to accepted decisions must include their reason and impact.
