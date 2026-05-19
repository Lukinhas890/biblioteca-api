from datetime import datetime
from datetime import timedelta

class Emprestimo:
    def __init__(self, devolucao_real, status, livro, usuario):
        self.data_emprestimo = datetime.today()
        self.devolucao_prevista = datetime.today() + timedelta(days=7)
        self.devolucao_real = devolucao_real
        self.status = status
        self.livro = livro
        self.usuario = usuario
    
    def __str__(self):
        return f'{self.data_emprestimo} - {self.devolucao_prevista} - {self.devolucao_real} - {self.status}'