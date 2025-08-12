import os
import docx

def convert_docx_to_txt_utf8_remove_linebreaks(input_folder, output_folder):
  """
  Converts all docx files in the input folder to txt files in the output folder, saving them with UTF-8 encoding and removing line breaks.

  Args:
    input_folder: The path to the folder containing the docx files.
    output_folder: The path to the folder where the txt files will be saved.
  """
  for filename in os.listdir(input_folder):
    if filename.endswith(".docx"):
      # Get the full path of the docx file
      docx_file = os.path.join(input_folder, filename)

      # Get the filename without the extension
      filename_without_ext = os.path.splitext(filename)[0]

      # Get the full path of the output txt file
      txt_file = os.path.join(output_folder, filename_without_ext + ".txt")

      # Open the docx file
      doc = docx.Document(docx_file)

      # Extract the text from the docx file and remove line breaks
      full_text = " ".join([para.text.strip() for para in doc.paragraphs])

      # Write the text to the txt file with UTF-8 encoding
      with open(txt_file, "w", encoding="utf-8") as f:
        f.write(full_text)

# Specify the input and output folders
input_folder = "D:/Test/New folder"
output_folder = "D:/Test/Output"

# Convert all docx files
convert_docx_to_txt_utf8_remove_linebreaks(input_folder, output_folder)

print(f"Successfully converted all docx files in '{input_folder}' to txt files with UTF-8 encoding and removed line breaks, saving them in '{output_folder}'")