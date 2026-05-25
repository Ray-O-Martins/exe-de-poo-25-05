from abc import ABC, abstractmethod

# notificador abstrato —------------------------------------------------

class Notificador(ABC):

    @abstractmethod
    def notificar(self, mensagem):
        pass

#notificador de email —---------------------------------------------------

class NotificadorEmail(Notificador):

    def notificar(self, mensagem):
        print(f"Email enviado: {mensagem}")

# notificador sms —--------------------------------------------------------

class NotificadorSMS(Notificador):

    def notificar(self, mensagem):
        print(f"SMS enviado: {mensagem}")

# notificador push —-------------------------------------------------------

class NotificadorPush(Notificador):

    def notificar(self, mensagem):
        print(f"Push enviado: {mensagem}")

#notificações —-----------------------------------------------------------

class CentralNotificacoes:

    def __init__(self):
        self.notificadores = []

    def adicionar_notificador(self, notificador):
        self.notificadores.append(notificador)

    def enviar_para_todos(self, mensagem):

        for notificador in self.notificadores:
            notificador.notificar(mensagem)

def main():

#teste —-------------------------------------------------------------------------------------

    email = NotificadorEmail()
    sms = NotificadorSMS()
    push = NotificadorPush()

    central = CentralNotificacoes()

    central.adicionar_notificador(email)
    central.adicionar_notificador(sms)
    central.adicionar_notificador(push)

    central.enviar_para_todos("A Vivo vai estar em manutenção as 20h para melhorar a experiencia dos clientes.")

if __name__ == "__main__":
    main()
