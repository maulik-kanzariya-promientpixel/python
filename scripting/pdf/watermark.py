from io import BytesIO
from PyPDF2 import PdfReader,PdfWriter

if(__name__ == "__main__"):
    print("please run merger.py")
    quit()

watermark_pdf = PdfReader("watermark.pdf")
watermark_page = watermark_pdf.pages[0]

def watermark(file):
    curr_pdf = PdfReader(file)
    pages = len(curr_pdf.pages)

    writer = PdfWriter()

    for page in range(pages):
        curr_page = curr_pdf.pages[page]
        curr_page.merge_page(watermark_page)
        writer.add_page(curr_page)
    
    out_buf = BytesIO()
    writer.write(out_buf)
    out_buf.seek(0)
    return out_buf
