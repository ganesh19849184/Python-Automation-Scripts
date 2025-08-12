import os


def merge_txt_files(input_folder, output_file):
    """
    Merges all TXT files in the input folder into a single output file, using UTF-8 encoding.
    file.txt needs to be manually created in ..../output/ folder

    Args:
        input_folder: The path to the folder containing the TXT files.
        output_file: The path to the output file where the merged content will be saved.
    """
    with open(output_file, "w", encoding="utf-8") as outfile:
        for filename in os.listdir(input_folder):
            if filename.endswith(".txt"):
                filepath = os.path.join(input_folder, filename)
                with open(filepath, "r", encoding="utf-8") as infile:
                    for line in infile:
                        outfile.write(line)
                    # Add a newline character between each file content
                    outfile.write("\n")


# Example usage
input_folder = "D:/Test2/TXT"
output_file = "D:/Test2/output/file.txt"

merge_txt_files(input_folder, output_file)

print(f"Merged TXT files successfully to: {output_file}")