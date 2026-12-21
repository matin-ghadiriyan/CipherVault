# CipherVault

**Secure Secrets & Cryptographic Key Management Platform**

CipherVault is a secure, API-first platform designed to manage sensitive application data, cryptographic keys, and access permissions across multiple projects and environments.

It provides a centralized solution for storing, encrypting, accessing, versioning, and auditing sensitive information such as API keys, database credentials, access tokens, and encryption keys.

## Features

### Core Features
- Secure storage of application secrets.
- Strong encryption using AES-256-GCM.
- Cryptographic key management.
- Envelope encryption architecture.
- Secret versioning and restoration.
- Multiple projects and environments.
- Personal and organizational workspaces.

### Access Management
- User authentication and authorization.
- Role-Based Access Control (RBAC).
- Workspace and project-level permissions.
- Service accounts for application access.
- Credential expiration and revocation.

### Security
- Argon2id password hashing.
- Access and refresh token management.
- Rate limiting.
- Secure API design.
- Audit logging.
- Secret expiration and lifecycle management.

### API
- RESTful API.
- Versioned endpoints.
- Request validation.
- Standardized error responses.
- OpenAPI documentation.

### Python SDK
A dedicated Python SDK is planned to allow developers to integrate CipherVault into their applications without manually handling HTTP requests.

## Architecture

CipherVault follows a **Modular Monolith** architecture with a multi-tenant design.

The backend is built with Flask and exposes a REST API that can be consumed by external applications and future SDKs.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend language |
| Flask | Web framework |
| MySQL | Database |
| SQLAlchemy | ORM |
| Flask-Migrate | Database migrations |
| Cryptography | Encryption |
| Argon2 | Password hashing |
| Flask-JWT-Extended | Authentication |
| Flask-Limiter | Rate limiting |
| Marshmallow | Data validation |
| Flask-Smorest | API documentation |
| Structlog | Structured logging |

## Project Structure

```text
CipherVault/
├── src/
│   └── ciphervault/
│       ├── api/
│       ├── modules/
│       ├── core/
│       ├── infrastructure/
│       └── tasks/
├── migrations/
├── tests/
├── docs/
├── scripts/
├── deployment/
├── .env.example
├── .gitignore
├── pyproject.toml
├── requirements.txt
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/CipherVault.git
cd CipherVault
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Configuration

Create a `.env` file based on `.env.example` and configure your environment variables.

Never commit real credentials, encryption keys, or production secrets to version control.

## Development Status

<badge>Under Development</badge>

CipherVault is currently in its initial development phase.

Planned development stages:

- [x] Project concept and architecture planning
- [ ] Backend foundation
- [ ] Authentication and user management
- [ ] Workspace and organization management
- [ ] Project and environment management
- [ ] Cryptography engine
- [ ] Secrets management
- [ ] Key management
- [ ] Access control
- [ ] Audit logging
- [ ] Service accounts
- [ ] Python SDK
- [ ] Security testing
- [ ] Production deployment

## Security Notice

CipherVault is under active development and is not yet recommended for production use.

Security-sensitive components will require dedicated testing, auditing, and review before production deployment.

## License

To be determined.