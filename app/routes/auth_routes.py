from fastapi import APIRouter, HTTPException, Form
import requests
import os
from dotenv import load_dotenv

load_dotenv()

router = APIRouter(prefix="/auth", tags=["Authentication"])

@router.post("/login")
def login(username: str = Form(...), password: str = Form(...)):
    """Authenticate user against Keycloak and return access token."""
    token_url = f"{os.getenv('KEYCLOAK_SERVER_URL')}realms/{os.getenv('KEYCLOAK_REALM')}/protocol/openid-connect/token"
    data = {
        "client_id": os.getenv("KEYCLOAK_CLIENT_ID"),
        "client_secret": os.getenv("KEYCLOAK_CLIENT_SECRET"),
        "grant_type": "password",
        "username": username,
        "password": password,
    }

    response = requests.post(token_url, data=data)
    if response.status_code != 200:
        raise HTTPException(status_code=response.status_code, detail=response.text)

    return response.json()
