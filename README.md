<div align="center">

# SentinelShield

### Security Event Monitoring · Secure API Foundation · Threat Detection Roadmap

A cybersecurity platform in development, built around a modular FastAPI backend. The current implementation establishes authentication, persistent security-event records, and API foundations for future detection and analytics modules.

**Project status: Under active development**

</div>

---

## Overview

SentinelShield is being developed as a security-monitoring platform. Its current scope focuses on the backend foundation: account registration and login, protected user access, database persistence, and an API for recording security events.

Machine-learning threat classification and a monitoring dashboard remain planned work; they are not represented as completed features.

## Implemented Functionality

- FastAPI application with modular route organisation.
- User registration and login endpoints.
- Password hashing and verification using Argon2.
- JWT-based authentication for protected endpoints.
- SQLite database initialisation.
- User, audit-log, and security-event data structures.
- Security-event API with event type, optional source IP, severity, and description.
- Interactive API documentation through Swagger UI.

## API Overview

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | Application status |
| GET | `/health` | Health check |
| POST | `/auth/register` | Register a user |
| POST | `/auth/login` | Authenticate and obtain a token |
| GET | `/auth/me` | Read the authenticated user's profile |
| POST | `/security/events/` | Record a security event |

The event severity field supports `low`, `medium`, `high`, and `critical`.

## Technology Stack

| Area | Technology |
|---|---|
| Language | Python |
| API framework | FastAPI |
| Database | SQLite |
| Password hashing | Argon2 |
| Authentication | JWT |
| API exploration | Swagger UI |
| Planned analytics | Scikit-learn (planned) |
| Planned frontend | React / JavaScript (planned) |

## Project Structure

```text
SentinelShield/
├── app/
│   ├── authentication/
│   │   ├── auth.py
│   │   ├── passwords.py
│   │   └── routes.py
│   ├── core/
│   │   ├── security.py
│   │   └── token.py
│   ├── encryption/
│   ├── threat_detection/
│   └── database.py
├── main.py
├── requirements.txt
└── .gitignore
```

## Run Locally

1. Clone the repository:

   ```bash
   git clone https://github.com/Abhirami-2006/SentinelShield.git
   cd SentinelShield
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   ```

   **Windows PowerShell**
   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Configure the application's required secret settings locally. Use a strong, unique secret and keep configuration files containing secrets out of version control.

5. Start the API:

   ```bash
   python -m uvicorn main:app --reload --port 8005
   ```

6. Open the interactive API documentation at `http://127.0.0.1:8005/docs`.

## Planned Development

- Dataset selection, cleaning, and feature engineering for intrusion detection.
- Machine-learning-based anomaly detection and threat classification.
- Model evaluation using precision, recall, F1-score, and confusion matrices.
- Explainable model outputs for analyst review.
- Security-event search, filtering, and incident workflows.
- React dashboard for security monitoring.
- Automated tests and deployment configuration.

## Security Notes

- Use local environment configuration for secrets.
- Do not commit API keys, JWT secrets, database files, or personal data.
- This project is a development prototype, not a production security product.

---

<div align="center">
An evolving cybersecurity engineering project.
</div>
