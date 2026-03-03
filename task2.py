import csv
from fpdf import FPDF
from datetime import datetime
import matplotlib.pyplot as plt


file_name = "sales.csv"
names = []
sales_values = []
total_sales = 0

with open(file_name, "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        name = row["Name"]
        sales = int(row["Sales"])
        names.append(name)
        sales_values.append(sales)
        total_sales += sales

average_sales = total_sales / len(sales_values)


plt.figure()
plt.bar(names, sales_values)
plt.xlabel("Employees")
plt.ylabel("Sales")
plt.title("Sales Chart")
plt.savefig("sales_chart.png")
plt.close()


class PDF(FPDF):
    def header(self):
        self.set_font("Arial", "B", 16)
        self.cell(0, 10, "Sales Analysis Report", ln=True, align="C")
        self.ln(5)

    def footer(self):
        self.set_y(-15)
        self.set_font("Arial", "I", 8)
        self.cell(0, 10, f"Page {self.page_no()}", align="C")

pdf = PDF()
pdf.add_page()
pdf.set_font("Arial", size=12)


today = datetime.now().strftime("%d-%m-%Y")
pdf.cell(0, 10, f"Date: {today}", ln=True)
pdf.ln(5)


pdf.set_font("Arial", "B", 12)
pdf.cell(60, 10, "Name", border=1)
pdf.cell(60, 10, "Sales", border=1, ln=True)


pdf.set_font("Arial", size=12)
for name, sales in zip(names, sales_values):
    pdf.cell(60, 10, name, border=1)
    pdf.cell(60, 10, str(sales), border=1, ln=True)

pdf.ln(10)


pdf.set_font("Arial", "B", 12)
pdf.cell(0, 10, f"Total Sales: {total_sales}", ln=True)
pdf.cell(0, 10, f"Average Sales: {average_sales:.2f}", ln=True)

pdf.ln(10)


pdf.image("sales_chart.png", w=120)


pdf.output("sales_report.pdf")

print("✅ Professional PDF Report Generated Successfully!")