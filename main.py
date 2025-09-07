from fastapi import FastAPI
from backend.services.podio_service import PodioService
from typing import List, Dict, Union
from fastapi.middleware.cors import CORSMiddleware



app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # Puerto de React
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def read_root():
    return {"API": "Active"}


@app.get("/juegos/{juego_id}/resultados", response_model=List[Dict[str, Union[str, int]]])
async def obtener_resultados(juego_id: int):
    """
    Endpoint para obtener los resultados de un juego específico.
    """
    return PodioService.obtener_resultados_por_juego(juego_id)


@app.get("/ObtenerJuegos", response_model=List[Dict[str, Union[int, str]]])
async def obtener_todos_juegos():
    """
    Obtener todos los juegos disponibles
    """
    return PodioService.obtener_todos_juegos()