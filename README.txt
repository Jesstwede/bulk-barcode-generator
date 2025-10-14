=====================================================
           BARCODE LABEL GENERATOR
=====================================================

This script generates library barcode labels in CODABAR
format for your TTP-244CE label printer. Each label includes:

- School name at the top
- Barcode in the center
- Barcode number at the bottom

-----------------------------------------------------
REQUIREMENTS AND DEPENDENCY INSTALLATION
-----------------------------------------------------

Make sure you have Python 3 installed, you can download this here:

https://www.python.org/downloads/

Make sure you download the right version for your OS

Before running the script, make sure all Python
dependencies are installed. Open a terminal and run:

    pip install reportlab pillow python-barcode

This will install:

- reportlab: for generating PDFs
- pillow: for handling images
- python-barcode: for generating CODABAR barcodes

-----------------------------------------------------
USAGE INSTRUCTIONS
-----------------------------------------------------

1. Prepare your CSV file:
   - Name it "barcodes.csv"
   - Put one unused barcode number per line

2. Customize your school name:
   - Open "make_labels.py" in a text editor
   - Locate the variable at the top:

       SCHOOL_NAME = "Tualatin High School"

   - Change it to your school name. Example:

       SCHOOL_NAME = "Fowler Middle School"

3. Save your changes.

4. Right click the file labeled "barcode_labels" and select "New Terminal at Folder"

5. Run the script from the terminal:

       python3 make_labels.py

6. The script will generate "barcode_labels.pdf"
   containing all your labels, ready for printing
   on 1.5” x 1” landscape labels.

-----------------------------------------------------
PRINTER INFORMATION & SETTINGS
-----------------------------------------------------

- Printer Model: TTP-244CE
- Label Size: 1.5" x 1" (landscape)
- Orientation: Landscape
- Scaling: 100%
- Margins: Off / Minimum
- Auto-Rotate: OFF
- Non-printable area: Set to 0 if possible

Steps to print:
1. Open "barcode_labels.pdf" in Adobe Acrobat Reader
   or another PDF viewer that supports scaling and
   precise printer settings.
2. Select your TTP-244CE printer.
3. Make sure the settings above are applied.
4. Print a test label to ensure barcode is legible
   for the scanner.
5. Adjust only the scaling slightly if the barcode
   does not fit perfectly.

-----------------------------------------------------
OPTIONAL CUSTOMIZATION
-----------------------------------------------------

- Label size: currently set to 1.5" x 1" (landscape)
- Font: Helvetica for school name and barcode number
- Margins: small top, bottom, and side margins for readability

You can adjust these in "make_labels.py" if needed.

=====================================================