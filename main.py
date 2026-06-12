from fastapi import FastAPI, Depends, HTTPException, status
from pydantic import BaseModel, Field
from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.orm import declarative_base, sessionmaker, Session
import os

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://postgres:postgres@localhost:5434/livraria"
)

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()


class Livro(Base):
    __tablename__ = "livros"

    id = Column(Integer, primary_key=True, index=True)
    titulo = Column(String, nullable=False)
    autor = Column(String, nullable=False)
    preco = Column(Float, nullable=False)
    quantidade = Column(Integer, default=0)


class LivroCreate(BaseModel):
    titulo: str = Field(..., min_length=1)
    autor: str = Field(..., min_length=1)
    preco: float = Field(..., gt=0)
    quantidade: int = 0


class LivroResponse(BaseModel):
    id: int
    titulo: str
    autor: str
    preco: float
    quantidade: int

    class Config:
        from_attributes = True


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


app = FastAPI()

Base.metadata.create_all(bind=engine)


@app.post(
    "/livros",
    response_model=LivroResponse,
    status_code=status.HTTP_201_CREATED
)
def criar_livro(
    livro: LivroCreate,
    db: Session = Depends(get_db)
):
    novo_livro = Livro(**livro.model_dump())

    db.add(novo_livro)
    db.commit()
    db.refresh(novo_livro)

    return novo_livro


@app.get("/livros", response_model=list[LivroResponse])
def listar_livros(
    db: Session = Depends(get_db)
):
    return db.query(Livro).all()


@app.get("/livros/{livro_id}", response_model=LivroResponse)
def buscar_livro(
    livro_id: int,
    db: Session = Depends(get_db)
):
    livro = db.query(Livro).filter(
        Livro.id == livro_id
    ).first()

    if not livro:
        raise HTTPException(
            status_code=404,
            detail="Livro não encontrado"
        )

    return livro


@app.put("/livros/{livro_id}", response_model=LivroResponse)
def atualizar_livro(
    livro_id: int,
    dados: LivroCreate,
    db: Session = Depends(get_db)
):
    livro = db.query(Livro).filter(
        Livro.id == livro_id
    ).first()

    if not livro:
        raise HTTPException(
            status_code=404,
            detail="Livro não encontrado"
        )

    livro.titulo = dados.titulo
    livro.autor = dados.autor
    livro.preco = dados.preco
    livro.quantidade = dados.quantidade

    db.commit()
    db.refresh(livro)

    return livro


@app.delete(
    "/livros/{livro_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def deletar_livro(
    livro_id: int,
    db: Session = Depends(get_db)
):
    livro = db.query(Livro).filter(
        Livro.id == livro_id
    ).first()

    if not livro:
        raise HTTPException(
            status_code=404,
            detail="Livro não encontrado"
        )

    db.delete(livro)
    db.commit()