#fpdf demo
import fpdf
pdf = fpdf.FPDF(orientation='P', unit='pt', format='A4')
# orientation P = PORTRAIT
# unit pt = points
# format A4 - Pentru hartie A4
#Acest format creaza PDF fara pagini
pdf.add_page()
# add text
pdf.set_font(family="Times", size=24, style="B")
pdf.cell(w=500, h=80, txt="Flatmate Bill", border=1, align="C", ln=1) #100 & 80 point units, align center
pdf.cell(w=100, h=40, txt="Period:", border=1) #no alignment => text on left , border = 0 - no rectangle
pdf.cell(w=150, h=40, txt="March 2026", border=1)


pdf.output("bill.pdf")