import smtplib, ssl
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.image import MIMEImage
from credentials import EMAIL_ADDRESS, EMAIL_PASSWORD


def create_image_attachment(image_path: str) -> MIMEImage:
    with open(image_path, "rb") as img_file:
        img = MIMEImage(img_file.read(), name=image_path)
    return img

def send_email(to_email: str, subject: str, body: str, image_path: str| None) -> None:
    host = "smtp.gmail.com"
    port = 465
    context = ssl.create_default_context()

    with smtplib.SMTP_SSL(host, port, context=context) as server:
        print('Logging in...')
        # server.ehlo()
        # server.starttls(context=context)
        # server.ehlo()
        server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)

        # Prepare Email...
        print('Sending email...') 
        msg = MIMEMultipart()
        msg["From"] = EMAIL_ADDRESS
        msg["To"] = to_email
        msg["Subject"] = subject

        msg.attach(MIMEText(body, "plain"))

        if image_path:
            img = create_image_attachment(image_path)
            msg.attach(img)

        server.sendmail(EMAIL_ADDRESS, to_email, msg.as_string())

        # Success
        print('Email sent successfully!')


if __name__ == "__main__":
    send_email(
        to_email="recipient@example.com",
        subject="Test Email",
        body="This is a test email with an image attachment.",
        image_path="cat.png"
    ) 
