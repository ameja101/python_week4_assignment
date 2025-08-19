def process_file():
    try:
        # Ask user for the file name
        filename = input("Enter the name of the file to read: ")

        # Try to open and read the file
        with open(filename, "r") as file:
            content = file.read()

        # Modify the content (for example, convert to uppercase)
        modified_content = content.upper()

        # Write the modified content into a new file
        new_filename = "modified_" + filename
        with open(new_filename, "w") as new_file:
            new_file.write("=== MODIFIED FILE ===\n")
            new_file.write(modified_content)

        print(f"✅ Success! Modified content written to '{new_filename}'")

    except FileNotFoundError:
        print("❌ Error: The file does not exist. Please check the filename and try again.")
    except PermissionError:
        print("⚠️ Error: You don’t have permission to read this file.")
    except Exception as e:
        print(f"⚠️ An unexpected error occurred: {e}")


# Run the program
if __name__ == "__main__":
    process_file()
# week_4_asgt.py
# This script reads a file, modifies its content, and writes it to a new file.
# It handles errors such as file not found and permission issues.   