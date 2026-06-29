from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

text = """
15-Year Wealth Planning Guide for Indian Investors

SIP:
Systematic Investment Plans help build wealth...

Mutual Funds:
Pool money from investors...

Stock Market:
Long term equity investing...

FD:
Safe fixed return investment...

Emergency Fund:
6–12 months savings...

Goal:
Build ₹1 Crore in 15 years...
"""

c = canvas.Canvas("data/wealth_sample.pdf", pagesize=letter)
c.drawString(100, 750, "15-Year Wealth Planning Guide")
c.drawString(100, 730, text[:900])
c.save()

print("PDF created successfully!")