
class Notification:
    def send(self, message):
        return f"[Generic] Sending message: {message}"


class EmailNotification(Notification):
    # Overrides send() to customize email delivery
    def send(self, message):
        base_msg = super().send(message)
        return f"{base_msg} -> Dispatched via SMTP Email."


class SMSNotification(Notification):
    # Overrides send() to customize SMS delivery
    def send(self, message):
        return f"[SMS] Text alert delivered: {message}"


n_base = Notification()
n_email = EmailNotification()
n_sms = SMSNotification()

print(n_base.send("System check complete."))
print(n_email.send("Your invoice is ready."))
print(n_sms.send("OTP: 849201"))