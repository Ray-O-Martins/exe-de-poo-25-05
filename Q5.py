from abc import ABC, abstractmethod
from typing import Protocol

# armazenador abc —------------------------------------------------

class Armazenador(ABC):

    @abstractmethod
    def salvar(self, dado):
        pass

# Amazenador de arquivo —---------------------------------------

class ArmazenadorArquivo(Armazenador):

    def salvar(self, dado):
        print(f"Salvando '{dado}' em arquivo local.")

#armazenamento —------------------------------------------------

class ArmazenadorBanco(Armazenador):

    def salvar(self, dado):
        print(f"Salvando '{dado}' no banco de dados.")

#protocooal —-----------------------------------------------------

class Salvavel(Protocol):

    def salvar(self, dado):
        pass

#nuvem —-------------------------------------------------------------

class ArmazenadorNuvem:

    def salvar(self, dado):
        print(f"Salvando '{dado}' na nuvem.")

#função abc —---------------------------------------------------------

def executar_salvamento_formal(armazenador: Armazenador, dado):
    armazenador.salvar(dado)

#função protocol —--------------------------------------------------

def executar_salvamento_flexivel(objeto: Salvavel, dado):
    objeto.salvar(dado)

def main():

#teste —----------------------------------------------------------------

    arquivo = ArmazenadorArquivo()
    banco = ArmazenadorBanco()
    nuvem = ArmazenadorNuvem()

    executar_salvamento_formal(arquivo, "Dados do usuário")
    executar_salvamento_formal(banco, "Relatório financeiro")

    executar_salvamento_flexivel(arquivo, "Backup local")
    executar_salvamento_flexivel(banco, "Logs")
    executar_salvamento_flexivel(nuvem, "Fotos")

if __name__ == "__main__":
    main()
