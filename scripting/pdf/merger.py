from io import BytesIO
from PyPDF2 import PdfMerger 
import sys

from watermark import watermark

if(len(sys.argv) < 3):
    print("at least two pdfs argument is required to merge")
    quit()

_,*pdfs_list = sys.argv

print(pdfs_list)

merger = PdfMerger()

for pdf in pdfs_list:
    try:
        with open(pdf,"rb") as curr:
            merger.append(curr)
    except:
        print("failed to read",pdf)


merged_buffer = BytesIO()
merger.write(merged_buffer)
merger.close()
merged_buffer.seek(0)

watermarked_buffer = watermark(merged_buffer)

try:
    name = input("enter merged pdf name : ").strip() or "output"
except:
    print("name is not valid default name is output.pdf")

with open(name+".pdf","wb") as output:
    output.write(watermarked_buffer.read())

print("pdf is generated.")