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

    # --- ROTA PARA CADASTRAR NOVAS MÁQUINAS NO BANCO ---
class NovaMaquina(BaseModel):
    numero_serial: str
    descricao: str

@app.post("/cadastrar-maquina")
async def cadastrar(maquina: NovaMaquina, db: Session = Depends(get_db)):
    nova_maquina = models.Maquina(
        numero_serial=maquina.numero_serial, 
        descricao=maquina.descricao
    )
    db.add(nova_maquina)
    db.commit() # Salva a informação definitivamente no banco de dados
    return {"mensagem": f"Máquina '{maquina.descricao}' cadastrada com sucesso!"}
# ==========================================
# ROTAS DO CARDÁPIO DE PRODUTOS
# ==========================================

class NovoProduto(BaseModel):
    nome_produto: str
    preco_venda: float
    categoria: str

@app.post("/cadastrar-produto")
async def cadastrar_produto(produto: NovoProduto, db: Session = Depends(get_db)):
    """Rota para você cadastrar as bebidas no sistema"""
    novo_produto = models.Produto(
        nome_produto=produto.nome_produto, 
        preco_venda=produto.preco_venda,
        categoria=produto.categoria
    )
    db.add(novo_produto)
    db.commit()
    return {"mensagem": f"Produto '{produto.nome_produto}' cadastrado com sucesso por R$ {produto.preco_venda}!"}

@app.get("/produtos")
async def listar_produtos(db: Session = Depends(get_db)):
    """Rota que a maquininha vai acessar para baixar o cardápio na tela"""
    lista_de_produtos = db.query(models.Produto).all()
    return lista_de_produtos

# ==========================================
# ROTAS DE VENDAS (O CAIXA)
# ==========================================

class NovaVenda(BaseModel):
    numero_serial: str
    nome_produto: str
    quantidade: int
    valor_total: float

@app.post("/registrar-venda")
async def registrar_venda(venda: NovaVenda, db: Session = Depends(get_db)):
    """Rota que a maquininha usa para avisar que uma venda foi feita"""
    nova_venda = models.Venda(
        numero_serial=venda.numero_serial,
        nome_produto=venda.nome_produto,
        quantidade=venda.quantidade,
        valor_total=venda.valor_total
    )
    db.add(nova_venda)
    db.commit()
    
    return {
        "status": "sucesso", 
        "mensagem": f"Venda registrada! {venda.quantidade}x {venda.nome_produto} - Total: R$ {venda.valor_total}"
    }