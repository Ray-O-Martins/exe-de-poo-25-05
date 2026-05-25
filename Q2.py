from abc import ABC, abstractmethod

#classe abs funcionario —-------------------------------------------------------------------------

class Funcionario(ABC):

    def __init__(self, nome, cpf):
        self.nome = nome
        self.cpf = cpf

    def mostrar_dados(self):
        print(f"Nome: {self.nome}")
        print(f"CPF: {self.cpf}")

    @abstractmethod
    def calcular_pagamento(self):
        pass


# funcionadio assalariado —-----------------------------------------------------------

class FuncionarioAssalariado(Funcionario):

    def __init__(self, nome, cpf, salario_mensal):
        super().__init__(nome, cpf)
        self.salario_mensal = salario_mensal

    def calcular_pagamento(self):
        return self.salario_mensal


#funcionario horista —-----------------------------------------------------------------

class FuncionarioHorista(Funcionario):

    def __init__(self, nome, cpf, horas_trabalhadas, valor_hora):
        super().__init__(nome, cpf)
        self.horas_trabalhadas = horas_trabalhadas
        self.valor_hora = valor_hora

    def calcular_pagamento(self):
        return (self.horas_trabalhadas
            * self.valor_hora)

# funcionario comissado —---------------------------------------------------------

class FuncionarioComissionado(Funcionario):

    def __init__(self,nome,cpf,total_vendas,percentual_comissao):
        super().__init__(nome, cpf)
        self.total_vendas = total_vendas
        self.percentual_comissao = percentual_comissao

    def calcular_pagamento(self):
        return (self.total_vendas
            * self.percentual_comissao)

# empresa —------------------------------------------------------------------------------

class Empresa:

    def __init__(self, nome):
        self.nome = nome
        self.funcionarios = []

    def adicionar_funcionario(
        self,
        funcionario):
        self.funcionarios.append(funcionario)

    def listar_funcionarios(self):

        print(f"\n Funcionários da empresa "
            f"{self.nome}:")

        for funcionario in self.funcionarios:
            funcionario.mostrar_dados()
            print("-" * 30)

    def mostrar_folha_pagamento(self):

        print("\nFolha de pagamento:")

        for funcionario in self.funcionarios:
            pagamento = (funcionario.calcular_pagamento())

            print(f"{funcionario.nome} "
                f"-> "
                f"R$ {pagamento:.2f}")

def main():

#teste -------------------------------------------------
    empresa = Empresa("INOVA")

    funcionario1 = FuncionarioAssalariado("Mara do Carmo", "151.151.151-51", 5000)
    funcionario2 = FuncionarioHorista("Bruno Marques", "252.252.252-22", 160,30)
    funcionario3 = FuncionarioComissionado("Alex Arturino de Souza", "733.733.733-33", 18000, 0.10)

    empresa.adicionar_funcionario(funcionario1)
    empresa.adicionar_funcionario(funcionario2)
    empresa.adicionar_funcionario(funcionario3)
    
    empresa.listar_funcionarios()
    empresa.mostrar_folha_pagamento()

if __name__ == "__main__":
    main()