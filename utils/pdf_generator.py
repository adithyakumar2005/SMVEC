from fpdf import FPDF

class TicketPDF(FPDF):
    def header(self):
        self.set_font('helvetica', 'B', 16)
        self.cell(0, 10, "SMVEC 2K25 FEST TICKET", ln=True, align='C')

    def footer(self):
        self.set_y(-15)
        self.set_font('helvetica', '', 10)
        self.cell(0, 10, '© SMVEC 2K25 Fest Team - All Rights Reserved', align='C')

    def add_ticket_info(self, user_name, event_name, app_no):
        self.set_font('helvetica', '', 12)
        self.ln(20)
        self.cell(0, 10, f"Name: {user_name}", ln=True)
        self.cell(0, 10, f"Event: {event_name}", ln=True)
        self.cell(0, 10, f"Application Number: {app_no}", ln=True)

        self.ln(10)
        self.set_font('helvetica', 'B', 12)
        self.cell(0, 10, "Rules & Regulations:", ln=True)
        self.set_font('helvetica', '', 11)
        rules = [
            "- Bring this ticket to the venue.",
            "- Valid college ID must be shown.",
            "- Entry closes 15 mins before event.",
            "- No misconduct tolerated.",
            "- Enjoy and share your feedback!"
        ]
        for rule in rules:
            self.cell(0, 8, rule, ln=True)

def generate_ticket_pdf(user_name, event_name, app_no, output_path):
    pdf = TicketPDF()
    pdf.add_page()
    pdf.add_ticket_info(user_name, event_name, app_no)
    pdf.output(output_path)
