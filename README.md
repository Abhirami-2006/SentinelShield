# 🛡️ SentinelShield
### AI/ML-Powered Cybersecurity Threat Detection Platform

SentinelShield is a cybersecurity project designed to build an intelligent security monitoring platform using Python, FastAPI, Artificial Intelligence, and Machine Learning.

The goal is to develop a system that can identify suspicious activities, detect potential cyber threats, monitor security events, and provide meaningful insights through an interactive dashboard.

**Project Status:** 🚧 Under Development

---

## 🎯 Project Objectives

- Develop a secure authentication system.
- Implement intelligent network threat detection.
- Integrate Machine Learning models for identifying suspicious activities.
- Monitor and record security events.
- Generate alerts for potential threats.
- Build an interactive cybersecurity monitoring dashboard.

## 🛠️ Technology Stack

| Component | Technology |
|---|---|
| Backend | Python |
| API Framework | FastAPI |
| Database | SQLite |
| Password Security | Argon2 |
| Authentication | JWT |
| API Testing | Swagger UI |
| Frontend | React, JavaScript, CSS (planned) |
| Machine Learning | Scikit-learn (planned) |

## ✅ Implemented Features

### 1. Backend Foundation
- FastAPI application setup.
- Modular project architecture.
- API routing and endpoint organization.
- Health-check endpoint.

### 2. Secure Authentication
- User registration.
- User login.
- Password hashing using Argon2.
- Password verification.
- JWT-based authentication.
- Protected user profile endpoint.
- Duplicate username and email handling.

### 3. Database Integration
- SQLite database connection.
- User table creation.
- Audit log table initialization.
- Secure password hash storage.

### 4. API Documentation
Interactive API documentation using Swagger UI.

Access locally at:

`http://127.0.0.1:8005/docs`

## 📁 Project Structure

```text
SentinelShield/
│
├── app/
│   ├── api/
│   ├── authentication/
│   │   ├── auth.py
│   │   ├── passwords.py
│   │   └── routes.py
│   │
│   ├── core/
│   │   ├── security.py
│   │   └── token.py
│   │
│   ├── encryption/
│   ├── security/
│   ├── threat_detection/
│   │
│   ├── database.py
│   └── __init__.py
│
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## 🔐 Authentication API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Application status |
| GET | `/health` | Health check |
| POST | `/auth/register` | Register a user |
| POST | `/auth/login` | Authenticate a user |
| GET | `/auth/me` | Access protected user profile |

## 🚀 Running the Project

### 1. Clone the repository

```bash
git clone https://github.com/Abhirami-2006/SentinelShield.git
```

### 2. Navigate to the project

```bash
cd SentinelShield
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure the application

Create a local `app/core/config.py` file containing your own securely generated JWT secret key, the JWT algorithm setting, and token expiration setting.

Do not upload this file or your secret key to GitHub.

### 6. Start the server

```bash
python -m uvicorn main:app --reload --port 8005
```

Open `http://127.0.0.1:8005/docs` to explore the API.

## 🔭 Upcoming Development

The following features are planned and have not yet been implemented:

- Cybersecurity dataset collection and preprocessing.
- Machine Learning-based intrusion detection.
- Anomaly detection using Isolation Forest.
- Threat classification using Random Forest.
- Explainable AI for threat predictions.
- Risk scoring and threat severity classification.
- Security event monitoring and incident management.
- Controlled cyberattack simulation environment.
- Real-time notifications using WebSockets.
- Interactive React cybersecurity dashboard.
- Data visualization and security analytics.

## 🎯 Long-Term Vision

The long-term goal is to evolve SentinelShield into an intelligent cybersecurity monitoring platform for startups, businesses, and organizations.

The platform aims to combine secure authentication, AI-driven threat detection, explainable security insights, and real-time monitoring in one unified system
