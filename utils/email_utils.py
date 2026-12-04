# utils/email_utils.py

import smtplib
import os
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.application import MIMEApplication
from config import Config

def send_confirmation_email(to_email, name, event_name, event_date, venue, pdf_path):
    from_email = Config.MAIL_USERNAME
    password = Config.MAIL_PASSWORD

    subject = "🎉 Fest Registration Successful"
    body = f"""
    Hello {name},

    ✅ You have successfully registered for the event: {event_name}!

    📅 Date: {event_date}
    📍 Venue: {venue}

    Please find your fest ticket attached as a PDF.

    Thank you,
    SMVEC 2K25 Fest Team
    """

    msg = MIMEMultipart()
    msg['From'] = from_email
    msg['To'] = to_email
    msg['Subject'] = subject

    msg.attach(MIMEText(body, 'plain'))

    with open(pdf_path, 'rb') as f:
        part = MIMEApplication(f.read(), _subtype='pdf')
        part.add_header('Content-Disposition', 'attachment', filename=os.path.basename(pdf_path))
        msg.attach(part)

    with smtplib.SMTP_SSL(Config.MAIL_SERVER, Config.MAIL_PORT) as smtp:
        smtp.login(from_email, password)
        smtp.send_message(msg)
