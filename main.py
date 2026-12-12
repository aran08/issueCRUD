from fastapi import FastAPI

app = FastAPI()

@app.get('/health')
def health_check():
    return {"status": "Ok"}

items = [
    {"id": 1, "name": "Item 1"},
    {"id": 2, "name": "Item 2"},
    {"id": 3, "name": "Item 3"}
]

@app.get('/items')
def get_items():
    return items

@app.get('/items/{item_id}')
def get_item(item_id: int):
    for item in items:
        if item["id"] == item_id:
            return item
    return {"error": "Item not found"}

@app.post('/items')
def create_item(item: dict):
    item["id"] = max(item["id"] for item in items) + 1 if items else 1
    items.append(item)
    return items