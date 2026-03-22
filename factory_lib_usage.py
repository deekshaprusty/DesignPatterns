from factory import send_notification, Notification, NotificationCreator


class SlackNotificationCreator(NotificationCreator):
    def createNotification(self):
        return Slack()

class Slack(Notification):
    def __init__(self) -> None:
        super().__init__()
        self.notificationType = 'Slack'

    def send(self, message):
        return print(self.baseNotification.format(notificationType=self.notificationType, message=message))


send_notification(SlackNotificationCreator(), 'order shipped')

