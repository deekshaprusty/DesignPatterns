from factory import send_notification, Notification, notificationTypeToSystemMap

class Slack(Notification):
    def __init__(self) -> None:
        super().__init__()
        self.notificationType = 'Slack'

    def send(self, message):
        return print(self.baseNotification.format(notificationType=self.notificationType, message=message))

notificationTypeToSystemMap['Slack'] = Slack

send_notification('Email', 'order shipped')

