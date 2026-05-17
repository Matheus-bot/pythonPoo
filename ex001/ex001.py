# Declaração de Classe
class Aluno:
    def def__init__(self):
        #Atributos de Instância
        self.nome = ""
        self.idade = 0

    # métodos de Instância
    def aniversario(self):
        self.idade += 1

    def mensagem(self):
        return f"{self.nome} é Aluno(a) e tem {self.idade} anos de idade."

#Declaração de Objetos
a1 = Aluno()
a1.nome = "Maria"
a1.idade = 23
print(a1.mensagem())

