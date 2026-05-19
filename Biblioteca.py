from Livro import Livro
from Usuario import Usuario, Aluno, Professor
from Emprestimo import Emprestimo
from datetime import datetime
from datetime import timedelta
from exceptions import UsuarioNaoEncontrado, LivroNaoEncontrado, LimiteEmprestimoAtingido, LivroIndisponivel, EmprestimoNaoEncontrado


class Biblioteca:
    def __init__(self):
        self.lista_usuarios = []
        self.lista_livros = []
        self.lista_emprestimo = []

    def cadastrar_usuario(self, nome, id, tipo): 
        if tipo.lower() == "professor":
            usuario = Professor(nome, id)
            self.lista_usuarios.append(usuario)
        elif tipo.lower() == "aluno":
            usuario = Aluno(nome, id)
            self.lista_usuarios.append(usuario)
        else:
            print("Tipo de usuário inválido!")
        return usuario

    def cadastrar_livro(self, titulo, autor, ISBN, ano, genero):
        livro = Livro(titulo, autor, ISBN, ano, genero)
        self.lista_livros.append(livro)
        return livro

    def realizar_emprestimo(self, id, ISBN):
        usuario_encontrado = None
        livro_encontrado = None

        for usuario in self.lista_usuarios:
           if usuario.id == id:
              usuario_encontrado = usuario
              break
           
        if usuario_encontrado is None:
           raise UsuarioNaoEncontrado()
    
        for livro in self.lista_livros:
            if livro.ISBN == ISBN:
                livro_encontrado = livro
                break

        if livro_encontrado is None:
            raise LivroNaoEncontrado() 
        
        if usuario_encontrado.emprestimos_ativos < usuario_encontrado.limite_emprestimo:
            if livro_encontrado._disponivel:
                 usuario_encontrado.emprestimos_ativos +=1
                 livro_encontrado.emprestar()
                 emprestimo = Emprestimo(None, "Ativo", livro_encontrado, usuario_encontrado)
                 self.lista_emprestimo.append(emprestimo)
                 print(f"Empréstimo de {livro_encontrado.titulo} para {usuario_encontrado.nome} concluído!")
            else:
                raise LivroIndisponivel

        else:
            raise LimiteEmprestimoAtingido()

        return emprestimo

    def devolver_livro(self, id, ISBN):
        usuario_encontrado = None
        livro_encontrado = None
        emprestimo_encontrado = None
    
        for usuario in self.lista_usuarios:
           if usuario.id == id:
              usuario_encontrado = usuario
              break
           
        if usuario_encontrado is None:
           raise UsuarioNaoEncontrado()
        
        for livro in self.lista_livros:
            if livro.ISBN == ISBN:
                livro_encontrado = livro
                break

        if livro_encontrado is None:
            raise LivroNaoEncontrado()
        
        for emprestimo in self.lista_emprestimo:
            if livro_encontrado == emprestimo.livro and usuario_encontrado == emprestimo.usuario and emprestimo.status == "Ativo":
                emprestimo_encontrado = emprestimo
                break
        
        if emprestimo_encontrado:     
            livro_encontrado.devolver()
            usuario_encontrado.emprestimos_ativos -= 1
            emprestimo_encontrado.status = "Finalizado"
            emprestimo_encontrado.devolucao_real = datetime.today()
            print(f"Devolução de {livro_encontrado.titulo} realizada na data {emprestimo_encontrado.devolucao_real}!")
        else:
            raise EmprestimoNaoEncontrado()

        return emprestimo

    def listar_livros(self):
        for livro in self.lista_livros:
            print (f"{livro.titulo} - {livro.autor} - {livro.ISBN} - {livro.ano} - {livro.genero} - {livro._disponivel}")

    def verificar_atraso(self, id, ISBN):
        usuario_encontrado = None
        livro_encontrado = None
        emprestimo_encontrado = None

        for usuario in self.lista_usuarios:
           if usuario.id == id:
              usuario_encontrado = usuario
              break
           
        if usuario_encontrado is None:
           print("Usuário inexistente")
           return
            
        for livro in self.lista_livros:
            if livro.ISBN == ISBN:
                livro_encontrado = livro
                break

        if livro_encontrado is None:
            print("Livro inexistente")
            return
        
        for emprestimo in self.lista_emprestimo:
            if livro_encontrado == emprestimo.livro and usuario_encontrado == emprestimo.usuario and emprestimo.status == "Ativo":
                emprestimo_encontrado = emprestimo
                break

        if emprestimo_encontrado is None:
            print("Nenhum empréstimo ativo encontrado")
            return

        if datetime.today() > emprestimo_encontrado.devolucao_prevista:
            print("Devolução atrasada!!!")
        else:
            print("Não há atraso")
        



