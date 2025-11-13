from fastapi import APIRouter, Depends
from app.dependencies import get_current_user, role_required

router = APIRouter(prefix="/secure", tags=["Secure"])

@router.get("/profile")
def profile(user=Depends(get_current_user)):
    """Accessible by all logged-in users."""
    return {"user_info": user}

@router.get("/admin")
def admin_access(user=Depends(role_required("admin"))):
    """Restricted to users with 'admin' role."""
    return {"message": "Welcome, Admin!", "user": user}
