import json

books = []

def handle_request(method, path, data=None):
    if path != "/books":
        return {"error": "Unknown path"}
    
    if method == "GET":
        total = len(books)
        available = sum(1 for b in books if b.get("status")=="available")
        return {"books": books, "total": total, "available": available}
    
    elif method == "POST":
        if not isinstance(data, dict) or "title" not in data:
            return {"error": "Malformed payload"}
        books.append(data)
        return {"status": "Book added", "book": data}
    
    else:
        return {"error": f"Invalid HTTP verb '{method}'"}

print(handle_request("POST", "/books", {"title":"1984","author":"Orwell","status":"available"}))
print(handle_request("GET", "/books"))