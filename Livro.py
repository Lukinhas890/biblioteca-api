class Livro:
    def __init__(self, titulo, autor, ISBN, ano, genero):
        self.titulo = titulo
        self.autor = autor
        self.ISBN = ISBN
        self.ano = ano
        self.genero = genero
        self._disponivel = True

    def __str__(self):
        return f'{self.titulo} - {self.autor} - {self.ISBN} - {self.ano} - {self.genero} - {self._disponivel}'

    def emprestar(self):
        self._disponivel = False

    def devolver(self):
        self._disponivel = True