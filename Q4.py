from typing import Protocol

# protocol —------------------------------------------------------------------

class Imprimivel(Protocol):

    def imprimir(self):
        pass

# boleto —-------------------------------------------------------------------

class Boleto:

    def __init__(self, codigo, valor):
        self.codigo = codigo
        self.valor = valor

    def imprimir(self):
        print(f"Imprimindo boleto {self.codigo} no valor de R$ {self.valor:.2f}")

# etiqueta —------------------------------------------------------------------

class Etiqueta:

    def __init__(self, destinatario, endereco):
        self.destinatario = destinatario
        self.endereco = endereco

    def imprimir(self):
        print(f"Etiqueta para {self.destinatario} - {self.endereco}")

#relatorio simples —------------------------------------------------------

class RelatorioSimples:

    def __init__(self, titulo):
        self.titulo = titulo

    def imprimir(self):
        print(f"Imprimindo relatório: {self.titulo}")

def processar_impressao(item: Imprimivel):
    item.imprimir()

def main():

#teste —-------------------------------------------------------------------

    boleto = Boleto("000000000000001", 380.54)
    etiqueta = Etiqueta("Rayssa Oliveira", "Rua Mariziano Alves, 123")
    relatorio = RelatorioSimples("Relatório Financeiro.")

    processar_impressao(boleto)
    processar_impressao(etiqueta)
    processar_impressao(relatorio)

if __name__ == "__main__":
    main()