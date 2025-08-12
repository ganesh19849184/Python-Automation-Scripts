import openpyxl
import json

def import_text_from_json(input_json_path, output_excel_path):
    # Load the JSON file
    with open(input_json_path, 'r', encoding='utf-8') as json_file:
        json_data = json.load(json_file)

    # Load the original Excel file
    wb_output = openpyxl.load_workbook(output_excel_path)
    sheet_output = wb_output.active

    # Iterate through each cell in the JSON data
    for cell_id, cell_text in json_data.items():
        row_number, col_number = map(int, cell_id.split('_'))
        # Write the text back to the corresponding cell
        sheet_output.cell(row=row_number, column=col_number, value=cell_text)

    # Save the updated Excel file
    wb_output.save(output_excel_path)
    print(f"Imported data from {input_json_path} and updated {output_excel_path}")

# Example usage
import_text_from_json('output_json_with_yellow_highlighted_cells.json', 'Translation Needed Batch 2_VI.xlsx')
