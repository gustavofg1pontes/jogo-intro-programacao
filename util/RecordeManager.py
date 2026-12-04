class RecordeManager:
    def __init__(self):
        self.arquivo = "pontuacoes.txt"
        self.primeiro = 0
        self.segundo = 0
        self.terceiro = 0
        
    def carregar_pontuacoes(self):
        try:
            with open(self.arquivo, 'r', encoding='utf-8') as arquivo:
                linhas = arquivo.readlines()
                self.primeiro = int(linhas[0].strip())
                self.segundo = int(linhas[1].strip())
                self.terceiro = int(linhas[2].strip())
                return [self.primeiro, self.segundo, self.terceiro]
        except (FileNotFoundError, IndexError, ValueError):
            return [0, 0, 0]
        
    def atualizar(self, pontos):
        if pontos > self.primeiro:
            self.primeiro = pontos
        elif pontos > self.segundo:
            self.segundo = pontos
        elif pontos > self.terceiro:
            self.terceiro = pontos

        with open(self.arquivo, 'w', encoding='utf-8') as arquivo:
            arquivo.write(f"{self.primeiro}\n{self.segundo}\n{self.terceiro}\n")          