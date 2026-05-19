from fastapi import FastAPI, status, HTTPException
from Biblioteca import Biblioteca
from pydantic import BaseModel
from exceptions import UsuarioNaoEncontrado, LivroNaoEncontrado, LimiteEmprestimoAtingido, LivroIndisponivel, EmprestimoNaoEncontrado

app = FastAPI()

biblioteca = Biblioteca()

class Usuario(BaseModel):
    nome: str
    id: int
    tipo: str

class Livro(BaseModel):
    titulo: str
    autor: str
    ISBN: int
    ano: int
    genero: str

class EmprestimoRequest(BaseModel):
    id: int
    ISBN: int

@app.get("/livros")
def listar_livros():
    return biblioteca.listar_livros()

@app.post("/usuario", status_code=201)
def cadastrar_usuario(usuario: Usuario):
    return biblioteca.cadastrar_usuario(usuario)

@app.post("/livro", status_code=201)
def cadastrar_livro(livro: Livro):
    return biblioteca.cadastrar_livro(livro)

@app.post("/emprestimo", status_code=201)
def realizar_emprestimo(dados: EmprestimoRequest):
    try:
        emprestimo = biblioteca.realizar_emprestimo(dados.id, dados.ISBN)
        return emprestimo
    except UsuarioNaoEncontrado:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
    except LivroNaoEncontrado:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
    except LimiteEmprestimoAtingido:
        raise HTTPException(status_code=422)
    except LivroIndisponivel: 
        raise HTTPException(status_code=status.HTTP_409_CONFLICT)
    
@app.patch("/devolucao")
def devolver_livro(dados: EmprestimoRequest):
    try:
        devolucao = biblioteca.devolver_livro(dados.id, dados.ISBN)
        return devolucao
    except UsuarioNaoEncontrado:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
    except LivroNaoEncontrado:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
    except EmprestimoNaoEncontrado:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
