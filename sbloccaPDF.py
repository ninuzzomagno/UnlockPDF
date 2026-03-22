from pypdf import PdfReader,PdfWriter
import sys
argv = sys.argv
reader = PdfReader(argv[1])
reader.decrypt(argv[2])
writer = PdfWriter(clone_from = reader)
with open(argv[1],"wb") as file:
    writer.write(file)

            
             