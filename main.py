import os
import smtplib
import ssl
from email.message import EmailMessage


SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 465


def main() -> None:
    sender_email = os.getenv("EMAIL")
    app_password = os.getenv("EMAIL_PA")
    recipient_email = sender_email # os.getenv("EMAIL_TO")

    if not sender_email or not app_password or not recipient_email:
        raise SystemExit(
            "Set EMAIL, EMAIL_PA (your Gmail app password), and EMAIL_TO "
            "environment variables before running this script."
        )

    message = EmailMessage()
    message["Subject"] = "Test email from Python"
    message["From"] = sender_email
    message["To"] = recipient_email
    message.set_content("Hello! This email was sent securely using Python.")

    tls_context = ssl.create_default_context()
    with smtplib.SMTP_SSL(
        SMTP_SERVER,
        SMTP_PORT,
        context=tls_context,
        timeout=30,
    ) as smtp:
        smtp.login(sender_email, app_password)
        smtp.send_message(message)

    print("Email sent successfully.")


if __name__ == "__main__":
    main()
