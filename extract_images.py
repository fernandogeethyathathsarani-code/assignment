import fitz

doc = fitz.open("CamScanner 2026-02-01 11.50.pdf")
for i in range(len(doc)):
    for img in doc.get_page_images(i):
        xref = img[0]
        pix = fitz.Pixmap(doc, xref)
        if pix.n - pix.alpha < 4:       # this is GRAY or RGB
            pix.save(f"image_{i}_{xref}.png")
        else:               # CMYK: convert to RGB first
            pix1 = fitz.Pixmap(fitz.csRGB, pix)
            pix1.save(f"image_{i}_{xref}.png")
            pix1 = None
        pix = None
doc.close()
