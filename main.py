
from fastapi import FastAPI

from app.database import initialize_database, create_users_table
from app.authentication.routes import router as auth_router

initialize_database()
create_users_table()

app = FastAPI(
    title="SentinelShield",
    description="AI/ML Powered Cybersecurity System",
    version="1.0.0"
)

# Register authentication routes
app.include_router(auth_router)


@app.get("/")
def home():
    return {
        "project": "SentinelShield",
        "status": "Running",
        "database": "Connected"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "database": "connected",
        "security_system": "active"
    }

