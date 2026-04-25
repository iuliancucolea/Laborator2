from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Gestiune inventar", version="1.0.0")

# 1. Definirea modelului de date
class Produs(BaseModel):
    id: int
    nume: str
    pret: float
    stoc: int = 0

# 2. Baza de date temporară (în memorie)
inventar: list[Produs] = []

# 3. Endpoint-urile (Rutele)

@app.get("/")
def radacina():
    return {"mesaj": "Bun venit la laboratorul de FastAPI!"}

@app.get("/produse")
def obtine_toate_produsele():
    return inventar

@app.get("/produse/{produs_id}")
def obtine_produs(produs_id: int):
    for produs in inventar:
        if produs.id == produs_id:
            return produs
    raise HTTPException(status_code=404, detail="Produsul nu a fost găsit.")

@app.post("/produse", status_code=201)
def adauga_produs(produs: Produs):
    inventar.append(produs)
    return produs

@app.delete("/produse/{produs_id}")
def sterge_produs(produs_id: int):
    for index, produs in enumerate(inventar):
        if produs.id == produs_id:
            produs_sters = inventar.pop(index)
            return {"mesaj": "Succes", "produs_sters": produs_sters}
    raise HTTPException(status_code=404, detail="Produsul nu există.")

@app.put("/produse/{produs_id}")
def actualizeaza_produs(produs_id: int, produs_nou: Produs):
    for index, produs in enumerate(inventar):
        if produs.id == produs_id:
            inventar[index] = produs_nou
            return {"mesaj": "Produs actualizat", "produs": produs_nou}
    raise HTTPException(status_code=404, detail="Produsul nu a fost găsit pentru actualizare.")
