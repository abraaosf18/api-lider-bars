from sqlalchemy import Column, Integer, String, Boolean, Float
from database import Base

# --- TABELA DE MÁQUINAS ---
class Maquina(Base):
    __tablename__ = "maquinas_autorizadas"

    id_maquina = Column(Integer, primary_key=True, index=True)
    numero_serial = Column(String, unique=True, index=True)
    descricao = Column(String)
    ativa = Column(Boolean, default=True)

# --- NOVA TABELA DE PRODUTOS ---
class Produto(Base):
    __tablename__ = "produtos"

    id_produto = Column(Integer, primary_key=True, index=True)
    nome_produto = Column(String, index=True)
    preco_venda = Column(Float)
    categoria = Column(String)

    # --- NOVA TABELA DE VENDAS ---
class Venda(Base):
    __tablename__ = "vendas"

    id_venda = Column(Integer, primary_key=True, index=True)
    numero_serial = Column(String, index=True) # Para saber qual caixa vendeu
    nome_produto = Column(String)
    quantidade = Column(Integer)
    valor_total = Column(Float)