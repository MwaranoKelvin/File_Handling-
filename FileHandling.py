#Creating a file
def create_file():
    filename = input("Enter the name of the file to create (e.g., 'myfile.txt')")
    content = input("Enter the content you want to write into the file: ")

    try: 
        with open(filename, 'w') as file:
            file.write(content)
        print(f"✅ File '{filename}' created successfully!")
    except IOError:
        print("Error: Could not create or write to the file.")
    except Exception as e:
        print(f"Unexpected error: {e}")
create_file()




def read_and_modify_file():
    try:
        # Ask user for the input filename
        input_filename = input("Enter the name of the file to read: ")

        # Try to open and read the file
        with open(input_filename, 'r') as infile:
            content = infile.read()

        # Modify the content (example: convert to uppercase)
        modified_content = content.upper()

        # Create a new filename for the modified content
        output_filename = "modified_" + input_filename

        # Write the modified content to the new file
        with open(output_filename, 'w') as outfile:
            outfile.write(modified_content)

        print(f"Modified content written to '{output_filename}' successfully.")

    except FileNotFoundError:
        print("Error: The file does not exist.")
    except IOError:
        print("Error: The file could not be read or written.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

# Run the function
read_and_modify_file()
