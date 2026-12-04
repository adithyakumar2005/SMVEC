def generate_ticket(user_name, event_name, application_number, output_path):
    c = canvas.Canvas(output_path, pagesize=A4)
    width, height = A4

    c.setFont("Helvetica", 22)
    c.drawCentredString(width/2, height - 80, "🎉 SMVEC 2K25 FEST TICKET")

    c.setFont("Helvetica", 14)
    c.drawString(80, height - 150, f"👤 Name: {user_name}")
    c.drawString(80, height - 180, f"📌 Event: {event_name}")
    c.drawString(80, height - 210, f"🆔 Application No: {application_number}")

    rules = [
        "- Bring this ticket to the venue.",
        "- Valid college ID must be shown.",
        "- Entry closes 15 mins before event.",
        "- No misconduct tolerated.",
        "- Enjoy the event and give feedback!"
    ]
    c.setFont("Helvetica", 12)
    c.drawString(80, height - 260, "📋 Rules & Regulations:")
    c.setFont("Helvetica", 11)
    y = height - 280
    for rule in rules:
        c.drawString(100, y, f"• {rule}")
        y -= 20

    qr_data = f"{application_number} | {user_name} | {event_name}"
    qr_img = qrcode.make(qr_data)
    qr_path = f"temp_qr_{application_number}.png"
    qr_img.save(qr_path)
    c.drawImage(qr_path, width - 200, height - 300, width=100, height=100)
    os.remove(qr_path)

    c.setFont("Helvetica", 10)
    c.drawCentredString(width/2, 50, "© SMVEC 2K25 Fest Team - All Rights Reserved")
    c.save()

    return output_path  # ✅ This fixes the issue
