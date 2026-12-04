import datetime
import os
import re
import qrcode
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4

def sanitize_filename(text):
    return re.sub(r'[\\/*?:"<>|]', "_", text)

def generate_ticket(name, event_name, event_date, venue):
    os.makedirs("static/tickets", exist_ok=True)
    safe_name = sanitize_filename(name.replace(' ', '_'))
    safe_event = sanitize_filename(event_name.replace(' ', '_'))
    output_path = f"static/tickets/{safe_name}_{safe_event}.pdf"

    c = canvas.Canvas(output_path, pagesize=A4)
    width, height = A4

    # Title
    c.setFont("Helvetica", 22)
    c.drawCentredString(width/2, height - 80, "🎉 SMVEC 2K25 FEST TICKET")

    # User Details
    c.setFont("Helvetica", 14)
    c.drawString(80, height - 150, f"👤 Name: {name}")
    c.drawString(80, height - 180, f"📌 Event: {event_name}")
    c.drawString(80, height - 210, f"🆔 Date: {event_date}")
    c.drawString(80, height - 240, f"📍 Venue: {venue}")

    # Rules
    c.setFont("Helvetica", 12)
    c.drawString(80, height - 280, "📋 Rules & Regulations:")
    rules = [
        "- Bring this ticket to the venue.",
        "- Valid college ID must be shown.",
        "- Entry closes 15 mins before event.",
        "- No misconduct tolerated.",
        "- Enjoy the event and give feedback!"
    ]
    y = height - 300
    c.setFont("Helvetica", 11)
    for rule in rules:
        c.drawString(100, y, f"• {rule}")
        y -= 20

    # QR Code
    qr_data = f"{name} | {event_name} | {event_date} | {venue}"
    qr_img = qrcode.make(qr_data)
    qr_path = f"temp_qr_{safe_name}.png"
    qr_img.save(qr_path)
    c.drawImage(qr_path, width - 200, height - 300, width=100, height=100)
    os.remove(qr_path)

    # Footer
    c.setFont("Helvetica", 10)
    c.drawCentredString(width/2, 50, "© SMVEC 2K25 Fest Team - All Rights Reserved")
    c.save()

    return output_path
