# File Read & Write with Error Handling
# Author: Duncan Nyaga Maina

def modify_content(content):
    """
    Modify the file content in some way.
    Here we simply convert the text to uppercase.
    You can change this logic as needed.
    """
    return content.upper()


def main():
    try:
        # Ask user for the filename to read
        input_file = input("Enter the name of the file to read: ")

        # Try opening the input file in read mode
        with open(input_file, "r") as file:
            content = file.read()

        # Modify the content
        modified_content = modify_content(content)

        # Ask user for the output filename
        output_file = input("Enter the name of the new file to write to: ")

        # Write modified content into new file
        with open(output_file, "w") as file:
            file.write(modified_content)

        print(f"✅ File '{input_file}' has been read and modified content saved to '{output_file}'")

    except FileNotFoundError:
        print("❌ Error: The file you specified does not exist.")
    except PermissionError:
        print("❌ Error: You don’t have permission to read or write this file.")
    except Exception as e:
        print(f"⚠️ An unexpected error occurred: {e}")


if __name__ == "__main__":
    main()
