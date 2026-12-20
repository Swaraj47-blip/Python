import pandas as pd
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet

# Read CSV file
data = pd.read_csv("sales_data.csv")

# Calculate total sales
data["Total"] = data["Quantity"] * data["Price"]

# Calculate summary
total_products = len(data)
total_quantity = data["Quantity"].sum()
total_sales = data["Total"].sum()

# Create PDF
pdf = SimpleDocTemplate(
    "Sales_Report.pdf",
    pagesize=A4
)

styles = getSampleStyleSheet()
content = []

# Report heading
content.append(Paragraph("Sales Analysis Report", styles["Title"]))
content.append(Spacer(1, 20))

# Summary
content.append(Paragraph(
    "Total Products: " + str(total_products),
    styles["Normal"]
))
content.append(Paragraph(
    "Total Quantity Sold: " + str(total_quantity),
    styles["Normal"]
))
content.append(Paragraph(
    "Total Sales: Rs. " + str(total_sales),
    styles["Normal"]
))
content.append(Spacer(1, 20))

# Create table
table_data = [["Product", "Quantity", "Price", "Total"]]

for index, row in data.iterrows():
    table_data.append([
        row["Product"],
        row["Quantity"],
        row["Price"],
        row["Total"]
    ])

table = Table(table_data)

table.setStyle([
    ("BACKGROUND", (0, 0), (-1, 0), colors.darkblue),
    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
    ("GRID", (0, 0), (-1, -1), 1, colors.black),
    ("ALIGN", (0, 0), (-1, -1), "CENTER"),
    ("PADDING", (0, 0), (-1, -1), 8)
])

content.append(table)

# Generate PDF
pdf.build(content)

print("PDF report generated successfully!")