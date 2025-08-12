import openpyxl
import json

def is_cell_highlighted_yellow(cell):
    # Check if the cell has a yellow fill color
    return cell.fill.fgColor.rgb == 'FFFFFF00' if cell.fill and cell.fill.fgColor.rgb else False
    

def export_text_to_json(input_excel_path, output_json_path):
    # Load the original Excel file
    wb_input = openpyxl.load_workbook(input_excel_path, read_only=True, data_only=True, keep_links=False, keep_vba=False)
    sheet_input = wb_input.active

    # Create a dictionary to store cell text with cell IDs for yellow highlighted cells only
    json_data = {}

    # Iterate through each cell in the original Excel file
    for row_number, row in enumerate(sheet_input.iter_rows(), start=1):
        for col_number, cell in enumerate(row, start=1):
            # Check if the cell is highlighted yellow and not blank
            if is_cell_highlighted_yellow(cell) and cell.value is not None:
                # Add the cell ID and text to the dictionary
                cell_id = f"{row_number}_{col_number}"
                cell_text = str(cell.value)
                json_data[cell_id] = cell_text

    # Save the dictionary to a JSON file
    with open(output_json_path, 'w', encoding='utf-8') as json_file:
        json.dump(json_data, json_file, ensure_ascii=False, indent=2)

    print(f"Exported data from yellow highlighted and non-blank cells to {output_json_path}")

# Example usage
export_text_to_json('Translation Needed Batch 2_VI.xlsx', 'output_json_with_yellow_highlighted_cells.json')
