from fastapi import FastAPI, Query
from pydantic import BaseModel, EmailStr, field_validator
from typing import Optional
import re

app = FastAPI(title="Data Validation API with Realtime Support")

# -------------------------
# ✅ Full Form Validation
# -------------------------
class UserData(BaseModel):
    name: str
    user_id: str
    age: int
    region: str
    phone: str
    email: Optional[EmailStr] = None

    @field_validator("name")
    def name_must_be_valid(cls, v):
        if not re.match(r"^[A-Za-z\s]{2,50}$", v):
            raise ValueError("Name must only contain letters and spaces (2–50 chars)")
        return v

    @field_validator("user_id")
    def id_must_be_valid(cls, v):
        if not re.match(r"^[A-Z0-9]{5,12}$", v):
            raise ValueError("ID must be 5–12 characters (A-Z, 0-9 only)")
        return v

    @field_validator("age")
    def age_must_be_valid(cls, v):
        if v < 1 or v > 120:
            raise ValueError("Age must be between 1 and 120")
        return v

    @field_validator("region")
    def region_must_be_valid(cls, v):
        allowed_regions = ["Asia", "Europe", "Africa", "America", "Oceania"]
        if v not in allowed_regions:
            raise ValueError(f"Region must be one of {allowed_regions}")
        return v

    @field_validator("phone")
    def phone_must_be_valid(cls, v):
        if not re.match(r"^\+?[0-9]{10,15}$", v):
            raise ValueError("Phone number must be 10–15 digits, may start with +")
        return v


@app.post("/validate")
async def validate_data(data: UserData):
    """Validate entire user data object"""
    return {"valid": True, "data": data.dict()}

# -------------------------
# ✅ Realtime Per-Field Validation
# -------------------------

@app.get("/validate/name")
def validate_name(name: str = Query(...)):
    if not re.match(r"^[A-Za-z\s]{2,50}$", name):
        return {"valid": False, "message": "Name must only contain letters and spaces (2–50 chars)"}
    return {"valid": True}

@app.get("/validate/user_id")
def validate_user_id(user_id: str = Query(...)):
    if not re.match(r"^[A-Z0-9]{5,12}$", user_id):
        return {"valid": False, "message": "ID must be 5–12 characters (A-Z, 0-9 only)"}
    return {"valid": True}

@app.get("/validate/age")
def validate_age(age: int = Query(...)):
    if age < 1 or age > 120:
        return {"valid": False, "message": "Age must be between 1 and 120"}
    return {"valid": True}

@app.get("/validate/region")
def validate_region(region: str = Query(...)):
    allowed_regions = ["Asia", "Europe", "Africa", "America", "Oceania"]
    if region not in allowed_regions:
        return {"valid": False, "message": f"Region must be one of {allowed_regions}"}
    return {"valid": True}

@app.get("/validate/phone")
def validate_phone(phone: str = Query(...)):
    if not re.match(r"^\+?[0-9]{10,15}$", phone):
        return {"valid": False, "message": "Phone number must be 10–15 digits, may start with +"}
    return {"valid": True}

@app.get("/validate/email")
def validate_email(email: EmailStr = Query(...)):
    return {"valid": True}

# -------------------------
# Root
# -------------------------
@app.get("/")
async def root():
    return {"message": "Welcome to Data Validation API. Use /docs to test."}

