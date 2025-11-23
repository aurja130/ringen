import os


def insert_geometry_into_base_file(base_file_path: str,
    output_file_name: str,
    output_dir: str,
    geometry_content: str,
    placeholder: str = "%_IMPORT_GEOMETRY"
):
    """
    Parses a base file, replaces a specified placeholder with the content
    of a geometry file, and saves the result to an output file in a
    specified directory.

    Args:
        base_file_path (str): The path to the base file (template).
        output_file_name (str): The name of the output file (e.g., "final_config.txt").
        output_dir (str): The directory where the output file should be saved.
        geometry_content (str): The content to insert into the base file.
        placeholder (str): The string in the base file to be replaced
                           by the geometry file content. Defaults to "%_IMPORT_GEOMETRY".
    """

    base_content = ""

    # 1. Read the content of the base file
    try:
        with open(base_file_path, 'r') as f:
            base_content = f.read()
    except FileNotFoundError:
        print(f"Error: Base file not found at '{base_file_path}'")
        return
    except IOError as e:
        print(f"Error reading base file '{base_file_path}': {e}")
        return

    # 3. Replace the placeholder with geometry content
    if placeholder not in base_content:
        print(f"Warning: Placeholder '{placeholder}' not found in base file. No replacement made.")
        return
    modified_content = base_content.replace(placeholder, geometry_content)

    # 4. Ensure the output directory exists
    try:
        os.makedirs(output_dir, exist_ok=True)
    except PermissionError:
        print(f"Error: Permission denied to create directory '{output_dir}'. "
              "Please check your permissions or choose a different directory.")
        return
    except Exception as e:
        print(f"An unexpected error occurred while creating directory '{output_dir}': {e}")
        return

    # 5. Save the modified content as the output file
    output_file_path = os.path.join(output_dir, output_file_name)
    try:
        with open(output_file_path, 'w') as f:
            f.write(modified_content)
        print(f"Successfully created: '{output_file_name}'")
    except IOError as e:
        print(f"Error writing output file '{output_file_name}': {e}")
    except Exception as e:
        print(f"An unexpected error occurred while writing output file '{output_file_name}': {e}")