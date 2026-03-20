from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Dict, List, Optional
import threading

router = APIRouter(tags=["items"])


class ItemCreate(BaseModel):
    name: str
    description: Optional[str] = None


class ItemUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None


class Item(BaseModel):
    id: int
    name: str
    description: Optional[str] = None


# 프로세스 메모리에만 저장되는 간단 실습용 저장소
items: Dict[int, Item] = {}
next_id: int = 1
_lock = threading.Lock()


@router.get("/items/{item_id}", response_model=Item)
def get_item(item_id: int):
    """
    간단 CRUD를 위한 예시.
    실제 저장소는 아래의 메모리 dict(items)에만 있습니다.
    """
    with _lock:
        item = items.get(item_id)

    if item is None:
        raise HTTPException(status_code=404, detail="Item not found")

    return item


@router.get("/items", response_model=List[Item])
def list_items():
    with _lock:
        return list(items.values())


@router.post("/items", response_model=Item, status_code=201)
def create_item(payload: ItemCreate):
    global next_id

    with _lock:
        item_id = next_id
        next_id += 1

        item = Item(id=item_id, name=payload.name, description=payload.description)
        items[item_id] = item

    return item


@router.patch("/items/{item_id}", response_model=Item)
def patch_item(item_id: int, payload: ItemUpdate):
    with _lock:
        current = items.get(item_id)
        if current is None:
            raise HTTPException(status_code=404, detail="Item not found")

        # Pydantic v2: unset 필드는 제외해서 부분 수정만 반영
        data = payload.model_dump(exclude_unset=True)
        updated = current.model_copy(update=data)
        items[item_id] = updated

    return items[item_id]


@router.delete("/items/{item_id}", status_code=204)
def delete_item(item_id: int):
    with _lock:
        if item_id not in items:
            raise HTTPException(status_code=404, detail="Item not found")
        del items[item_id]

    return None

