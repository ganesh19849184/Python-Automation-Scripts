import os
import pypandoc
from docx import Document

def convert_docx_to_html(docx_folder, html_folder):
    for filename in os.listdir(docx_folder):
        if filename.endswith(".docx"):
            docx_file = os.path.join(docx_folder, filename)
            html_file = os.path.join(html_folder, os.path.splitext(filename)[0] + ".html")

            try:
                # Explicitly specify UTF-8 encoding for pypandoc
                output = pypandoc.convert_file(docx_file, 'html', format='docx', outputfile=html_file, encoding='utf-8')
            except OSError:
                # Use UTF-8 encoding with python-docx
                document = Document(docx_file)
                with open(html_file, 'w', encoding='utf-8') as f:
                    f.write(document.save(f))

            print(f"Converted {docx_file} to {html_file} with UTF-8 encoding")

# Example usage: (Remember to replace with your actual folder paths)
docx_folder = "D:/test8/docxfiles"
html_folder = "D:/test8/htmlfiles"
convert_docx_to_html(docx_folder, html_folder)