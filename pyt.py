main.py
from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session
import models
from database import SessionLocal, engine

# Cria as tabelas automaticamente no banco de dados
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="API PDV - Sistema de Vendas")

class MaquinaLogin(BaseModel):
    numero_serial: str

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/autorizar-maquina")
async def verificar_maquina(maquina: MaquinaLogin, db: Session = Depends(get_db)):
    
    maquina_db = db.query(models.Maquina).filter(models.Maquina.numero_serial == maquina.numero_serial).first()
    
    if not maquina_db:
        raise HTTPException(status_code=401, detail="Máquina não cadastrada no sistema.")
        
    if not maquina_db.ativa:
        raise HTTPException(status_code=403, detail="Máquina bloqueada no sistema.")

    return {"status": "autorizado", "mensagem": f"Máquina '{maquina_db.descricao}' liberada para vendas!"}