import os
from docx import Document
import win32com.client

def convert_doc_to_docx(doc_path, docx_path):
    # Use win32com.client to interact with Word
    word = win32com.client.Dispatch("Word.Application")
    word.Visible = False  # Set to True if you want to see Word in action

    # Open the .doc file
    doc = word.Documents.Open(doc_path)
    
    # Save as .docx
    doc.SaveAs(docx_path, 16)  # 16 corresponds to the .docx format
    doc.Close()

    # Quit Word application
    word.Quit()

def batch_convert_docs_to_docx(folder_path):
    # Iterate through all files in the folder
    for filename in os.listdir(folder_path):
        if filename.endswith(".doc"):
            doc_path = os.path.join(folder_path, filename)
            docx_path = os.path.join(folder_path, f"{os.path.splitext(filename)[0]}.docx")

            # Convert .doc to .docx
            convert_doc_to_docx(doc_path, docx_path)

if __name__ == "__main__":
    folder_path = "D:\\test3\\New folder"  # Replace with the path to your folder
    batch_convert_docs_to_docx(folder_path)
