import os
import time
from pathlib import Path
from .interpolation import run_interpolation_pipeline
from typing import Optional
from fastapi import FastAPI

app = FastAPI()


@app.get("/")
async def root():
    return {"message": "Hello World"}

´´´
@app.get("/items/{item_id}")
def read_item(item_id: int, q: Optional[str] = None):
    return {"item_id": item_id, "q": q}
´´´

@app.get("/interpolate/")
async def interpolate(paths: List[str] = Query(None)):
    base_project_path = Path(__file__).resolve().parent
    progress = None
    run_interpolation_pipeline(paths, base_project_path, progress)
