from abc import ABC, abstractmethod
from dataclasses import dataclass


# Representa os dados de uma notificacao
@dataclass
class Notification:
    recipient: str
    message: str
    subject: str = ""


# Interface do padrao Strategy
class NotificationSender(ABC):

    @abstractmethod
    def send(self, notification: Notification) -> bool:
        pass


# Estrategia de envio por E-mail
class EmailSender(NotificationSender):

    def send(self, notification: Notification) -> bool:
        print("\n--- ENVIO POR E-MAIL ---")
        print(f"Destinatario: {notification.recipient}")
        print(f"Assunto: {notification.subject}")
        print(f"Mensagem: {notification.message}")
        print("E-mail enviado com sucesso!")
        return True


# Estrategia de envio por SMS
class SmsSender(NotificationSender):

    def send(self, notification: Notification) -> bool:
        print("\n--- ENVIO POR SMS ---")
        print(f"Telefone: {notification.recipient}")
        print(f"Mensagem: {notification.message}")
        print("SMS enviado com sucesso!")
        return True


# Estrategia de envio por Push
class PushSender(NotificationSender):

    def send(self, notification: Notification) -> bool:
        print("\n--- ENVIO POR PUSH ---")
        print(f"Dispositivo: {notification.recipient}")
        print(f"Mensagem: {notification.message}")
        print("Notificacao Push enviada com sucesso!")
        return True


# Classe abstrata do padrao Factory Method
class NotificationSenderFactory(ABC):

    @abstractmethod
    def create_sender(self) -> NotificationSender:
        pass


# Fabrica de E-mail
class EmailSenderFactory(NotificationSenderFactory):

    def create_sender(self) -> NotificationSender:
        return EmailSender()


# Fabrica de SMS
class SmsSenderFactory(NotificationSenderFactory):

    def create_sender(self) -> NotificationSender:
        return SmsSender()


# Fabrica de Push
class PushSenderFactory(NotificationSenderFactory):

    def create_sender(self) -> NotificationSender:
        return PushSender()


# Servico principal de notificacoes
class NotificationService:

    def send_notification(
        self,
        factory: NotificationSenderFactory,
        notification: Notification
    ) -> bool:

        sender = factory.create_sender()
        return sender.send(notification)


# Programa principal
def main():

    service = NotificationService()

    print("=== SISTEMA DE NOTIFICACOES ===")
    print("1 - E-mail")
    print("2 - SMS")
    print("3 - Push")

    option = input("\nEscolha o tipo de notificacao: ")

    factories = {
        "1": EmailSenderFactory,
        "2": SmsSenderFactory,
        "3": PushSenderFactory
    }

    if option not in factories:
        print("Opcao invalida!")
        return

    recipient = input("Informe o destinatario: ")
    message = input("Digite a mensagem: ")

    subject = ""
    if option == "1":
        subject = input("Informe o assunto do e-mail: ")

    notification = Notification(
        recipient=recipient,
        message=message,
        subject=subject
    )

    factory = factories[option]()

    result = service.send_notification(
        factory,
        notification
    )

    if result:
        print("\nOperacao concluida com sucesso!")
    else:
        print("\nFalha no envio da notificacao.")


if __name__ == "__main__":
    main()
