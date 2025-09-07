from backend import models

######################################
###########   JUEGOS  ################
######################################


def create_juego(db, nombre: str):
    """
    Creates a new juego record.
    """
    db_juego = models.Juego(nombre=nombre)
    db.add(db_juego)
    db.commit()
    db.refresh(db_juego)
    return db_juego


def get_juego(db, juego_id: int):
    """
    Reads a juego record by its ID.
    """
    return db.query(models.Juego).filter(models.Juego.id == juego_id).first()


def get_juego_por_nombre(db, nombre: str):
    """
    Reads a juego record by its NAME.
    """
    return db.query(models.Juego).filter(models.Juego.nombre == nombre).first()


def get_all_juegos(db):
    """
    Reads all juego records.
    """
    return db.query(models.Juego).all()


def update_juego(db, juego_id: int, nombre: str = None):
    """
    Updates an existing juego record.
    """
    db_juego = get_juego(db, juego_id)
    if db_juego:
        if nombre:
            db_juego.nombre = nombre
        db.commit()
        db.refresh(db_juego)
    return db_juego


def delete_juego(db, juego_id: int):
    """
    Deletes a juego record by its ID.
    """
    db_juego = get_juego(db, juego_id)
    if db_juego:
        db.delete(db_juego)
        db.commit()
        return {"message": f"Juego with id {juego_id} deleted successfully."}
    return {"message": f"Juego with id {juego_id} not found."}