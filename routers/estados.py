from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

import models
import schemas
from database import get_db

router = APIRouter(tags=["Estados"])


@router.get("/estados", response_model=list[schemas.EstadoRespuesta])
def obtener_estados(db: Session = Depends(get_db)):
    return db.query(models.Estado).order_by(models.Estado.id_estado).all()


@router.post("/estados/inicializar")
def inicializar_estados(db: Session = Depends(get_db)):
    estados_iniciales = ["Disponible", "Reservado", "No disponible", "Comprado"]

    for nombre in estados_iniciales:
        existe = db.query(models.Estado).filter(models.Estado.nombre_estado == nombre).first()

        if not existe:
            nuevo_estado = models.Estado(nombre_estado=nombre)
            db.add(nuevo_estado)
            db.commit()

            return {"mensaje": "Estados predeterminados cargados exitosamente"}