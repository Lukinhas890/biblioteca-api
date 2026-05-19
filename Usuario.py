class Usuario:
    def __init__(self, nome, id, limite_emprestimo):
        self.nome = nome
        self.id = id
        self.limite_emprestimo = limite_emprestimo
        self.emprestimos_ativos = 0

    def __str__(self):
        return f'{self.nome} - {self.id} - {self.limite_emprestimo} - {self.emprestimos_ativos}'

class Aluno(Usuario):
    def __init__(self, nome, id):
        super().__init__(nome, id, 3)

class Professor(Usuario):
    def __init__(self, nome, id):
        super().__init__(nome, id, 5)

