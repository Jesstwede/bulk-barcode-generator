from reportlab.lib.pagesizes import landscape
from reportlab.pdfgen import canvas
from reportlab.graphics.barcode import code128
from reportlab.lib.units import inch

# Label size in points (1 inch = 72 points)
label_width = 1.5 * inch
label_height = 1.0 * inch
label_size = (label_width, label_height)

# Margins
SIDE_MARGIN = 0.05 * inch  # small margin on left and right
TOP_MARGIN = 0.12 * inch   # space for school name
BOTTOM_MARGIN = 0.12 * inch

# Load barcode numbers from CSV (one per line)
with open("barcodes.csv") as f:
    numbers = [line.strip() for line in f if line.strip()]

# Create PDF with custom label size (landscape)
c = canvas.Canvas("barcode_labels.pdf", pagesize=label_size)

for num in numbers:
    # Draw "Tualatin High School" at the top
    c.setFont("Helvetica-Bold", 6)
    c.drawCentredString(label_width / 2, label_height - TOP_MARGIN, "Tualatin High School")

    # Space available for barcode
    available_height = label_height - TOP_MARGIN - BOTTOM_MARGIN

    # Desired barcode height (90% of available space)
    barcode_height = available_height * 0.9

    # Calculate target width
    target_width = label_width - 2 * SIDE_MARGIN

    # Temporary barcode to get natural width
    temp_barcode = code128.Code128(num, barHeight=barcode_height, barWidth=0.01 * inch)
    scale_factor = target_width / temp_barcode.width

    # Generate barcode and apply scaling
    barcode = code128.Code128(num, barHeight=barcode_height, barWidth=0.01 * inch)
    barcode.width *= scale_factor
    barcode.height *= scale_factor

    # Center horizontally
    barcode_x = (label_width - barcode.width) / 2

    # Center vertically between top and bottom margins
    barcode_y = BOTTOM_MARGIN + (available_height - barcode.height) / 2

    # Draw the barcode
    barcode.drawOn(c, barcode_x, barcode_y)

    # Draw number below barcode
    c.setFont("Helvetica", 6)
    c.drawCentredString(label_width / 2, BOTTOM_MARGIN / 2, num)

    # New page for next label
    c.showPage()

# Save PDF
c.save()
print("✅ Done! Your labels are in barcode_labels.pdf")

