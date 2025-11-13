from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import jwt
from .keycloak_config import keycloak_openid

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

def get_current_user(token: str = Depends(oauth2_scheme)):
    try:
        userinfo = keycloak_openid.userinfo(token)
        return userinfo
    except Exception:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token"
        )

def role_required(required_role: str):
    def wrapper(token: str = Depends(oauth2_scheme)):
        try:
            userinfo = keycloak_openid.userinfo(token)
            roles = userinfo.get("realm_access", {}).get("roles", [])
            if required_role not in roles:
                raise HTTPException(status_code=403, detail="Insufficient role")
            return userinfo
        except Exception:
            raise HTTPException(status_code=401, detail="Invalid token")
    return wrapper
