import os
import mammoth

# Specify the folder containing DOCX files
folder_path = "D:/test9/docxfilesnew"

# Iterate through each DOCX file in the folder
for filename in os.listdir(folder_path):
    if filename.endswith(".docx"):
        file_path = os.path.join(folder_path, filename)

        # Open the DOCX file in binary mode
        with open(file_path, "rb") as docx_file:
            try:
                # Convert DOCX to HTML using Mammoth
                result = mammoth.convert_to_html(docx_file)
                html = result.value  # Extract the HTML content

                # Create corresponding HTML file with the same name
                html_filename = os.path.splitext(filename)[0] + ".html"
                html_path = os.path.join(folder_path, html_filename)

                # Save the HTML content to the file
                with open(html_path, "w", encoding="utf-8") as f:
                    f.write(html)

                print(f"Converted {filename} to {html_filename}")

            except Exception as e:
                print(f"Error converting {filename}: {e}")