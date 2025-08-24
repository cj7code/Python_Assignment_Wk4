# file_challenge.py

"""
File Read & Write Challenge 🖋️
This program reads a file and writes a modified version to a new file.
It also demonstrates error handling when the file does not exist.
"""

def read_and_modify_file(input_filename, output_filename):
    try:
        # Open and read the input file
        with open(input_filename, "r") as infile:
            content = infile.read()

        # Modify the content (example: convert everything to uppercase)
        modified_content = content.upper()

        # Write the modified content to a new file
        with open(output_filename, "w") as outfile:
            outfile.write(modified_content)

        print(f"✅ File processed successfully. Modified version saved as '{output_filename}'")

    except FileNotFoundError:
        print(f"❌ Error: The file '{input_filename}' does not exist.")
    except PermissionError:
        print(f"❌ Error: You don’t have permission to read/write '{input_filename}'.")
    except Exception as e:
        print(f"⚠️ An unexpected error occurred: {e}")


if __name__ == "__main__":
    # Ask user for input filename
    input_file = input("Enter the name of the file to read: ").strip()
    output_file = "modified_" + input_file

    read_and_modify_file(input_file, output_file)
