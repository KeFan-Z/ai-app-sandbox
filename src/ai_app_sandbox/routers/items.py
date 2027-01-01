from datetime import UTC, datetime

from fastapi import APIRouter, HTTPException, Query

from ai_app_sandbox.schemas import ItemCreate, ItemRead, ItemUpdate

router = APIRouter(prefix="/items", tags=["items"])

# 内存存储：Day 29 会被 SQLAlchemy 替换，今天不要引入数据库代码
_items_db: dict[int, dict] = {}
_next_id: int = 1


def _now() -> datetime:
    return datetime.now(UTC)


@router.get("", response_model=list[ItemRead])
def list_items(
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100),
) -> list[dict]:
    items = sorted(_items_db.values(), key=lambda x: x["id"])
    return items[skip : skip + limit]


@router.get("/{item_id}", response_model=ItemRead)
def get_item(item_id: int) -> dict:
    item = _items_db.get(item_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Item not found")
    return item


@router.post("", response_model=ItemRead, status_code=201)
def create_item(payload: ItemCreate) -> dict:
    global _next_id
    item = {
        "id": _next_id,
        "name": payload.name,
        "description": payload.description,
        "price": payload.price,
        "created_at": _now(),
    }
    _items_db[_next_id] = item
    _next_id += 1
    return item


@router.put("/{item_id}", response_model=ItemRead)
def update_item(item_id: int, payload: ItemUpdate) -> dict:
    item = _items_db.get(item_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Item not found")
    updates = payload.model_dump(exclude_unset=True)
    item.update(updates)
    return item


@router.delete("/{item_id}", status_code=204)
def delete_item(item_id: int) -> None:
    if item_id not in _items_db:
        raise HTTPException(status_code=404, detail="Item not found")
    del _items_db[item_id]
