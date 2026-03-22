'''
I want to learn Factory pattern. Intuitively build on basic problem to reach the full factory pattern. I want you to give me problems which I will try to solve, and i will learn the concepts myself. Dont give the solution right away. 
You can give a series of problems so that i will slowly reach the level ans learn factory pattern. 
start with the first one.. let it be interactive.
'''

'''
Quick Recap: What You've Learned So Far
Step	Pattern	Key Idea
1	Simple Factory	A dictionary/function that maps a string to a class. Easy, but adding types means modifying the dictionary.
2	Factory Method	A Creator class with a createNotification() method. Subclasses override it. New types are added by creating new classes -- no existing code changes.

'''

class NotificationCreator:
    def createNotification(self):
        raise NotImplementedError

class Notification:
    def __init__(self) -> None:
        self.baseNotification = "Sending {notificationType}:{message}"

    def send(self, message):
        raise NotImplementedError("Subclass must implement this method")

class EmailNotification(Notification):
    def __init__(self) -> None:
        super().__init__()
        self.notificationType = 'Email'

    def send(self, message):
        return print(self.baseNotification.format(notificationType=self.notificationType, message=message))

class WhatsappNotification(Notification):
    def __init__(self) -> None:
        super().__init__()
        self.notificationType = 'Whatsapp'

    def send(self, message):
        return print(self.baseNotification.format(notificationType=self.notificationType, message=message))

class PushNotification(Notification):
    def __init__(self) -> None:
        super().__init__()
        self.notificationType = 'Push'

    def send(self, message):
        return print(self.baseNotification.format(notificationType=self.notificationType, message=message))  


class EmailNotificationCreator(NotificationCreator):
    def createNotification(self):
        return EmailNotification()

class WhatsappNotificationCreator(NotificationCreator):
    def createNotification(self):
        return WhatsappNotification()

class PushNotificationCreator(NotificationCreator):
    def createNotification(self):
        return PushNotification()

def send_notification(notificationCreator, message):
    notification = notificationCreator.createNotification()
    notification.send(message)


if __name__ == '__main__':
    # notification_type = input("Enter notification type: ")
    # message = input("Enter your message")
    send_notification(EmailNotificationCreator(), 'order shipped')


