from fastapi import APIRouter, HTTPException
from typing import List, Optional
from pydantic import BaseModel


router = APIRouter()


# Models
class ItemBase(BaseModel):
    name: str
    description: Optional[str] = None
    price: float
    tax: Optional[float] = None


class ItemCreate(ItemBase):
    pass


class Item(ItemBase):
    id: int
    
    class Config:
        from_attributes = True


# In-memory storage (replace with database in production)
items_db = {}
item_id_counter = 1


@router.get("/", response_model=List[Item])
async def get_items(skip: int = 0, limit: int = 10):
    """Get all items with pagination."""
    items = list(items_db.values())
    return items[skip: skip + limit]


@router.get("/{item_id}", response_model=Item)
async def get_item(item_id: int):
    """Get a specific item by ID."""
    if item_id not in items_db:
        raise HTTPException(status_code=404, detail="Item not found")
    return items_db[item_id]


@router.post("/", response_model=Item, status_code=201)
async def create_item(item: ItemCreate):
    """Create a new item."""
    global item_id_counter
    
    new_item = Item(
        id=item_id_counter,
        **item.model_dump()
    )
    items_db[item_id_counter] = new_item
    item_id_counter += 1
    
    return new_item


@router.put("/{item_id}", response_model=Item)
async def update_item(item_id: int, item: ItemCreate):
    """Update an existing item."""
    if item_id not in items_db:
        raise HTTPException(status_code=404, detail="Item not found")
    
    updated_item = Item(
        id=item_id,
        **item.model_dump()
    )
    items_db[item_id] = updated_item
    
    return updated_item


@router.delete("/{item_id}")
async def delete_item(item_id: int):
    """Delete an item."""
    if item_id not in items_db:
        raise HTTPException(status_code=404, detail="Item not found")
    
    del items_db[item_id]
    return {"message": "Item deleted successfully"}
