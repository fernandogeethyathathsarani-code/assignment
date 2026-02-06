import fitz

doc = fitz.open("CamScanner 2026-02-01 11.50.pdf")
for i in range(len(doc)):
    page = doc.load_page(i)
    pix = page.get_pixmap()
    pix.save(f"page_{i}.png")
doc.close()
