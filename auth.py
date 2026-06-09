from fastapi import HTTPException, Security
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
import os
from dotenv import load_dotenv

load_dotenv()
security = HTTPBearer()

def verify_token(credentials: HTTPAuthorizationCredentials = Security(security)):
    token = os.getenv("API_SECRET_TOKEN")
    if credentials.credentials != token:
        raise HTTPException(status_code=401, detail="Unauthorized")
    return credentials.credentials