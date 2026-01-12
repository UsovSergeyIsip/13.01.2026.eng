from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
import uvicorn

app = FastAPI()

class Repository:
    def __init__(self):
        self.toys = []
        self.next_id = 1

    def get_all(self):
        return self.toys

    def get_by_id(self, toy_id):
        for t in self.toys:
            if t["id"] == toy_id:
                return t
        return None

    def add(self, locomotive_number: int, car_count: int, material: str, description: str):
        toy = {
            "id": self.next_id,
            "locomotive_number": locomotive_number,
            "car_count": car_count,
            "material": material,
            "description": description
        }
        self.toys.append(toy)
        self.next_id += 1
        return toy

    def update(self, toy_id: int, locomotive_number=None, car_count=None, material=None, description=None):
        toy = self.get_by_id(toy_id)
        if not toy:
            return None
        if locomotive_number is not None:
            toy["locomotive_number"] = locomotive_number
        if car_count is not None:
            toy["car_count"] = car_count
        if material is not None:
            toy["material"] = material
        if description is not None:
            toy["description"] = description
        return toy

    def delete(self, toy_id: int):
        self.toys = [t for t in self.toys if t["id"] != toy_id]

repo = Repository()

@app.get("/api")
def get_all():
    return repo.get_all()

@app.post("/api/create")
def create(req: dict):
    return repo.add(
        int(req["locomotive_number"]),
        int(req["car_count"]),
        str(req["material"]),
        str(req["description"])
    )

@app.get("/api/get/{toy_id}")
def get(toy_id: int):
    toy = repo.get_by_id(toy_id)
    if toy is None:
        return {"error": "Not found"}
    return toy

@app.post("/api/update/{toy_id}")
def update(toy_id: int, req: dict):
    return repo.update(
        toy_id,
        locomotive_number=int(req.get("locomotive_number")) if req.get("locomotive_number") is not None else None,
        car_count=int(req.get("car_count")) if req.get("car_count") is not None else None,
        material=str(req.get("material")) if req.get("material") is not None else None,
        description=str(req.get("description")) if req.get("description") is not None else None
    )

@app.post("/api/delete/{toy_id}")
def delete(toy_id: int):
    repo.delete(toy_id)
    return {"ok": True}

app.mount("/", StaticFiles(directory="static", html=True), name="static")

uvicorn.run(app, host="127.0.0.1", port=8000)