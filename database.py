import os
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Pega a URL do banco do Render ou usa o localhost como padrão local
URL_BANCO = os.getenv("DATABASE_URL", "postgresql://postgres:admin123@localhost/liderbars_db")

# Corrige o prefixo caso o Render forneça no formato antigo
if URL_BANCO and URL_BANCO.startswith("postgres://"):
    URL_BANCO = URL_BANCO.replace("postgres://", "postgresql://", 1)

engine = create_engine(URL_BANCO)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()