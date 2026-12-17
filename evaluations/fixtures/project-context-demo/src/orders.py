def create_order(items):
    if not items:
        raise ValueError("empty order")
    return {"items": list(items), "status": "open"}
