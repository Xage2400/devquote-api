from fastapi import APIRouter, HTTPException, Depends
from fastapi.security import OAuth2PasswordRequestForm
from app.models.user import UserRegister, UserDB, UserResponse, TokenResponse
from app.core.auth import hash_password, verify_password, create_access_token
from app.core.database import get_table, USERS_TABLE
from boto3.dynamodb.conditions import Key

router = APIRouter(prefix="/auth", tags=["Auth"])


@router.post("/register", response_model=UserResponse, status_code=201)
async def register(user: UserRegister):
    table = get_table(USERS_TABLE)

    # Check if username already exists
    existing = table.get_item(Key={"username": user.username}).get("Item")
    if existing:
        raise HTTPException(status_code=400, detail="Username already taken")

    user_db = UserDB(
        username=user.username,
        hashed_password=hash_password(user.password),
    )
    table.put_item(Item=user_db.model_dump())
    return UserResponse(username=user_db.username, role=user_db.role)


@router.post("/login", response_model=TokenResponse)
async def login(form_data: OAuth2PasswordRequestForm = Depends()):
    table = get_table(USERS_TABLE)
    item = table.get_item(Key={"username": form_data.username}).get("Item")

    if not item or not verify_password(form_data.password, item["hashed_password"]):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = create_access_token({"sub": item["username"], "role": item.get("role", "user")})
    return TokenResponse(access_token=token)
