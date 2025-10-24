from fastapi import APIRouter, HTTPException
from ..schemas import User, UserCreate, UserUpdate
from ..models import users_db

router = APIRouter(prefix="/users", tags=["Users"])

# CREATE
@router.post("/", response_model=User)
def create_user(user: UserCreate):
    new_id = len(users_db) + 1
    new_user = User(id=new_id, **user.dict())
    users_db.append(new_user)
    return new_user

# READ ALL
@router.get("/", response_model=list[User])
def get_users():
    return users_db

# READ ONE
@router.get("/{user_id}", response_model=User)
def get_user(user_id: int):
    for user in users_db:
        if user.id == user_id:
            return user
    raise HTTPException(status_code=404, detail="User not found")

# UPDATE
@router.put("/{user_id}", response_model=User)
def update_user(user_id: int, user_update: UserUpdate):
    for i, user in enumerate(users_db):
        if user.id == user_id:
            updated_user = user.copy(update=user_update.dict(exclude_unset=True))
            users_db[i] = updated_user
            return updated_user
    raise HTTPException(status_code=404, detail="User not found")

# DELETE
@router.delete("/{user_id}")
def delete_user(user_id: int):
    for i, user in enumerate(users_db):
        if user.id == user_id:
            users_db.pop(i)
            return {"message": f"User {user_id} deleted"}
    raise HTTPException(status_code=404, detail="User not found")
