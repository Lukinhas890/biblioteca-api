class UsuarioNaoEncontrado (Exception):
    def __init__(self, message: str = "Usuário não encontrado"):
        self.message = message
        super().__init__(message)

class LivroNaoEncontrado (Exception):
    def __init__(self, message: str = "Livro não encontrado"):
        self.message = message
        super().__init__(message)

class LimiteEmprestimoAtingido (Exception):
    def __init__(self, message: str = "Limite de Emprestimo atingido"):
        self.message = message
        super().__init__(message)

class LivroIndisponivel (Exception):
    def __init__(self, message: str = "Livro Indisponível"):
        self.message = message
        super().__init__(message)

class EmprestimoNaoEncontrado (Exception):
    def __init__(self, message: str = "Empréstimo não encontrado"):
        self.message = message
        super().__init__(message)
