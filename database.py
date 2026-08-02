from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base

# TROQUE 'suasenha' PELA SENHA QUE VOCÊ CRIOU NO PGADMIN
URL_BANCO = "postgresql://postgres:admin123@localhost/liderbars_db"

engine = create_engine(URL_BANCO)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()