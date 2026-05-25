from abc import ABC, abstractclassmethod

#classe abstrata -------------------------------------------------------

class Midia(ABC):
    
    def __init__(self, titulo, duracao):
        self.titulo = titulo
        self.duracao = duracao
        
    def mostrar_info(self):
        print(f"Titulo:{self.titulo}")
        print(f"Duração:{self.duracao}")
        
    @abstractclassmethod
    def reproduzir(self):
        pass
    
#classe video -------------------------------------------------------------

class Video(Midia):
    
    def __init__(self, titulo, duracao, resolucao):
        super().__init__(titulo, duracao)
        self.resolucao = resolucao
        
    def reproduzir(self):
        print( f" Reproduzindo o video "
            f" '{self.titulo} ' "
            f" em{self.resolucao}.")
        
#class podcast ---------------------------------------------------------------

class Podcast(Midia):
    
    def __init__(self, titulo, duracao, apresentador):
        super().__init__(titulo, duracao)
        self.apresentador = apresentador
        
    def reproduzir(self):
        print(
            f" Reproduzindo podcast "
            f" ' {self.titulo}' "
            f"apresentado por: "
            f"{self.apresentador}."
        )
        
#class de texto narrado -------------------------------------------------------

class TxtNarrado(Midia):
    
    def __init__(self, titulo, duracao, idioma):
        super().__init__(titulo, duracao)
        self.idioma = idioma
    
    def reproduzir(self):
        print(f" Reproduzindo texto narrado "
            f" '{self.titulo}' "
            f" no idioma {self.idioma}.")
        
#class plataforma --------------------------------------------------------------

class Plataforma:
    
    def __init__(self,nome):
        self.nome = nome
        self.midias = []
        
    def adicionar_midia(self,midia):
        self.midias.append(midia)
        
    def listar_midias(self):
        
        print(f"\n Midias da plataforma {self.nome}: ")
        
        for midia in self.midias:
            midia.reproduzir()
            
    def reproduzir_todas(self):
        
        print("\nReproduzindo rodas as midias:")
        
        for midia in self.midias:
            midia.reproduzir()
            
#testes --------------------------------------------------------------------------

plataforma = Plataforma("EdUFAM")
video = Video( "Curso de POO","60 minutos"," 1080p")
podcast = Podcast("POO com python", "50 minutos", "Alternei")
texto = TxtNarrado("Introdução ao Python","30 minutos", "Portugues")

plataforma.adicionar_midia(video)
plataforma.adicionar_midia(podcast)
plataforma.adicionar_midia(texto)

plataforma.listar_midias()
plataforma.reproduzir_todas()
