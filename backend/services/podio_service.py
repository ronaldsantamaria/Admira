from contextlib import contextmanager
from backend.database import SessionLocal
from backend.crud import crud_juegos
from backend.crud import crud_podio

@contextmanager
def get_db_session():
    """Context manager para manejar sesiones de base de datos automáticamente"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

class PodioService:
    @staticmethod
    def obtener_resultados_por_juego(juego_id: int):
        """
        Obtiene los resultados de un juego ordenados por score con información completa
        """
        with get_db_session() as db:
            resultados = crud_podio.get_resultados_por_juego_optimizado(db, juego_id)
            
            # Armar lista de datos para la tabla
            tabla_data = []
            for i, resultado in enumerate(resultados, start=1):
                persona = resultado.juego_persona.persona
                tabla_data.append({
                    "Posición": i,
                    "Nombre": f"{persona.nombre} {persona.apellido}",
                    "Score Principal": resultado.score_principal,
                    "Score Desempate": resultado.score_desempate
                })
            
            return tabla_data
          
    @staticmethod
    def obtener_todos_juegos():
        """
        Obtiene todos los juegos disponibles
        """
        with get_db_session() as db:
            juegos = crud_juegos.get_all_juegos(db)
            return [
                {
                    "id": juego.id,
                    "nombre": juego.nombre
                }
                for juego in juegos
            ]