from fastapi import FastAPI
from . import models, database
from .routes import auth

# Create all tables (for initial run)
models.Base.metadata.create_all(bind=database.engine)

# App metadata for Swagger
app = FastAPI(
    title="Authentication Microservice",
    description="""
This service handles **user authentication**, including:
- User registration  
- Secure login  
- JWT access token generation  

It is part of the larger microservice architecture (Auth + User + Kafka + K8s).
""",
    version="1.0.0",
    contact={
        "name": "Auth Service API",
        "url": "https://example.com",
        "email": "support@example.com",
    },
    license_info={
        "name": "MIT License",
        "url": "https://opensource.org/licenses/MIT",
    },
)

# Routers
app.include_router(auth.router)

# Health check endpoint
@app.get("/", tags=["Health"])
def root():
    return {"message": "✅ Auth Service is running fine"}
