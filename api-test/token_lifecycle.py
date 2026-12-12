import hashlib
import secrets

import jwt

from datetime import datetime, timedelta, timezone

from fastapi import FastAPI, HTTPException, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel


app = FastAPI(title="SpinZone Token Lifecycle API")

# --------------------------------
# Configuration
# --------------------------------

SECRET_KEY = "replace-this-with-a-random-development-secret"
ALGORITHM = "HS256"

ACCESS_TOKEN_EXPIRE_MINUTES = 15
REFRESH_TOKEN_EXPIRE_DAYS = 7

security = HTTPBearer()

# In-memory refresh-token storage.
# Learning only: using a persistent database in production.
refresh_tokens = {}


# --------------------------------
# Request Schemas
# --------------------------------

class RefreshRequest(BaseModel): 
    refresh_token: str


# --------------------------------
# Access Token Functions
# --------------------------------

def create_access_token(user_id: str):
    now = datetime.now(timezone.utc)

    payload = {
        "sub": str(user_id),
        "type": "access",
        "iat": now,
        "exp": now + timedelta(
            minutes=ACCESS_TOKEN_EXPIRE_MINUTES
        )
    }

    token = jwt.encode(
        payload,
        SECRET_KEY,
        algorithm=ALGORITHM
    )

    return token


def verify_access_token(token: str):
    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        if payload.get("type") != "access":
            raise HTTPException(
                status_code=401,
                detail="Invalid token type"
            )

        user_id = payload.get("sub")

        if not user_id:
            raise HTTPException(
                status_code=401,
                detail="Invalid token payload"
            )

        return user_id

    except jwt.ExpiredSignatureError:
        raise HTTPException(
            status_code=401,
            detail="Access token expired"
        )

    except jwt.InvalidTokenError:
        raise HTTPException(
            status_code=401,
            detail="Invalid access token"
        )


# --------------------------------
# Refresh Token Functions
# --------------------------------

def hash_refresh_token(token: str):
    return hashlib.sha256(
        token.encode()
    ).hexdigest()


def create_refresh_token(user_id: str):
    token = secrets.token_urlsafe(32)

    token_hash = hash_refresh_token(token)

    refresh_tokens[token_hash] = {
        "user_id": str(user_id),
        "expires_at": (
            datetime.now(timezone.utc)
            + timedelta(days=REFRESH_TOKEN_EXPIRE_DAYS)
        ),
        "revoked": False
    }

    return token


# --------------------------------
# Issue Both Tokens
# --------------------------------

@app.post("/tokens/issue")
def issue_tokens(user_id: str):
    access_token = create_access_token(user_id)
    refresh_token = create_refresh_token(user_id)

    return {
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "bearer",
        "expires_in": ACCESS_TOKEN_EXPIRE_MINUTES * 60
    }


# --------------------------------
# Protected Profile Endpoint
# --------------------------------

@app.get("/profile")
def get_profile(
    credentials: HTTPAuthorizationCredentials = Depends(security)
):
    token = credentials.credentials

    user_id = verify_access_token(token)

    return {
        "message": "Profile accessed successfully",
        "user_id": user_id
    }


# --------------------------------
# Refresh Access Token + Rotate
# --------------------------------

@app.post("/auth/refresh")
def refresh_access_token(data: RefreshRequest):

    # 1. Hash the incoming refresh token
    token_hash = hash_refresh_token(data.refresh_token)

    # 2. Find the token in storage
    stored_token = refresh_tokens.get(token_hash)

    if not stored_token:
        raise HTTPException(
            status_code=401,
            detail="Invalid refresh token"
        )

    # 3. Reject revoked tokens
    if stored_token["revoked"]:
        raise HTTPException(
            status_code=401,
            detail="Refresh token has been revoked"
        )

    # 4. Check expiration
    if datetime.now(timezone.utc) >= stored_token["expires_at"]:
        stored_token["revoked"] = True

        raise HTTPException(
            status_code=401,
            detail="Refresh token expired. Please authenticate again."
        )

    # 5. Get the associated user
    user_id = stored_token["user_id"]

    # 6. Rotate the refresh token: invalidate the old token
    stored_token["revoked"] = True

    # 7. Generate new tokens
    new_access_token = create_access_token(user_id)
    new_refresh_token = create_refresh_token(user_id)

    return {
        "access_token": new_access_token,
        "refresh_token": new_refresh_token,
        "token_type": "bearer",
        "expires_in": ACCESS_TOKEN_EXPIRE_MINUTES * 60
    }
