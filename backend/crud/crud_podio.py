from backend import models

######################################
###########   PODIO    ###############
######################################

def get_resultados_por_juego_optimizado(db, juego_id: int):
    """
    Obtiene los resultados de un juego con JOIN optimizado
    """
    return (
        db.query(models.Resultado)
        .join(models.JuegoPersona)
        .join(models.Persona)
        .filter(models.JuegoPersona.id_juego == juego_id)
        .order_by(
            models.Resultado.score_principal.desc(),
            models.Resultado.score_desempate.desc()
        )
        .all()
    )