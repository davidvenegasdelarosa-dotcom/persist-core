import os 
from pathlib import Path
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

#Ruta de la base de datos
db_route = os.getenv("DATABASE_PATH", "data/persist.db")

#Nos aseguramos de que exista le directorio correspondiente
db_path = Path(db_route)
db_path.parent.mkdir(parents=True, exist_ok=True)

#Configuracion de SQLAlchemy
db_url = f"sqlite:///{db_path.as_posix()}"

engine = create_engine(
        db_url, connect_args={"check_same_thread": False}
        )

#Fabrica de sesiones
SessionLocal = sessionmaker(
            autocommit=False, autoflush=False, bind=engine
        )

#Clase base para los modelos de datos
Base = declarative_base()

#Dependencia para obtener sesiones de base de datos
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
