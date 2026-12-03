
import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker


class ConexionDB:

    def __init__(self, database_url=None):
        self.database_url = database_url or os.getenv(
            "DATABASE_URL",
            "sqlite:///book_manager.db"
        )

        self.engine = create_engine(self.database_url)

        self.Session = sessionmaker(
            bind=self.engine,
            expire_on_commit=False
        )

    def conectar(self):
        return self.engine.connect()

    def obtener_sesion(self):
        return self.Session()

    def cerrar(self):
        self.engine.dispose()

