from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Dict, List, Optional
import threading

router = APIRouter(tags=["users"])


class UserCreate(BaseModel):
    username: str
    email: Optional[str] = None


class UserUpdate(BaseModel):
    username: Optional[str] = None
    email: Optional[str] = None


class User(BaseModel):
    id: int
    username: str
    email: Optional[str] = None


# 프로세스 메모리에만 저장되는 간단 실습용 저장소
users: Dict[int, User] = {}
user_next_id: int = 1
_lock = threading.Lock()


@router.get("/users/{user_id}", response_model=User)
def get_user(user_id: int):
    with _lock:
        user = users.get(user_id)

    if user is None:
        raise HTTPException(status_code=404, detail="User not found")

    return user


@router.get("/users", response_model=List[User])
def list_users():
    with _lock:
        return list(users.values())


@router.post("/users", response_model=User, status_code=201)
def create_user(payload: UserCreate):
    global user_next_id

    with _lock:
        user_id = user_next_id
        user_next_id += 1

        user = User(id=user_id, username=payload.username, email=payload.email)
        users[user_id] = user

    return user


@router.patch("/users/{user_id}", response_model=User)
def patch_user(user_id: int, payload: UserUpdate):
    with _lock:
        current = users.get(user_id)
        if current is None:
            raise HTTPException(status_code=404, detail="User not found")

        data = payload.model_dump(exclude_unset=True)
        updated = current.model_copy(update=data)
        users[user_id] = updated

    return users[user_id]


@router.delete("/users/{user_id}", status_code=204)
def delete_user(user_id: int):
    with _lock:
        if user_id not in users:
            raise HTTPException(status_code=404, detail="User not found")
        del users[user_id]

    return None

