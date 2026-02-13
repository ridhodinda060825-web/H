class SaveNotificationPopup:
    def __init__(self, message):
        self.message = message
        self.show_popup()  

    def show_popup(self):
        print(self.message)  # Instead of showing an icon, now only the message is printed
