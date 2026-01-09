import os

def start():
    """Start the file deleter module"""
    print("\n=== FILE DELETER ===")
    
    while True:
        print("\nChoose action:")
        print("1. Delete a file")
        print("2. Show file information")
        print("3. Back to main menu")
        
        choice = input("Enter choice (1-3): ")
        
        if choice == "1":
            delete_file()
        elif choice == "2":
            file_info()
        elif choice == "3":
            break
        else:
            print("Please enter 1, 2, or 3")

def delete_file():
    """Delete a file with confirmation"""
    filename = input("\nEnter filename path to delete: ")
    filename = filename.strip('"').strip("'")
    # First check if file exists
    if not os.path.isfile(filename): 
        print(f"Error: File '{filename}' not found or is not a file")
        return
    
    # Ask for confirmation
    confirm = input(f"Are you SURE you want to delete '{filename}'? (yes/no): ")
    
    if confirm.lower() == "yes":
        try:
            os.remove(filename)
            print(f"File '{filename}' deleted successfully")
        except:
            print(f"Error: Cannot delete '{filename}'")
    else:
        print("Deletion cancelled")

def file_info():
    """Show information about a file"""
    filename = input("\nEnter filename: ")
    
    try:
        # First check if file exists
        if not os.path.isfile(filename):  
            print(f"Error: File '{filename}' not found or is not a file")
            return
            
        # Get file size
        size = os.path.getsize(filename)
        
        print(f"\n=== Information for '{filename}' ===")
        print("-" * 40)
        print(f"Size: {size} bytes")
        
        # Try to read as text file
        try:
            file = open(filename, "r")
            content = file.read()
            file.close()
            
            lines = content.split("\n")
            words = content.split()
            
            print(f"Lines: {len(lines)}")
            print(f"Words: {len(words)}")
            print(f"Characters: {len(content)}")
            
        except (UnicodeDecodeError, PermissionError):  
            print("Note: File cannot be read as text")
        
    except:
        print(f"Error: Cannot get information for '{filename}'")
