import os

def start():
    """Start the file reader module"""
    print("\n=== FILE READER ===")
    
    while True:
        print("\nChoose action:")
        print("1. Read a file")
        print("2. Create a new file")
        print("3. Back to main menu")
        
        choice = input("Enter choice (1-3): ")
        
        if choice == "1":
            read_file()
        elif choice == "2":
            create_file()
        elif choice == "3":
            break
        else:
            print("Please enter 1, 2, or 3")

def read_file():
    """Read and display a file"""
    filename = input("\nEnter filename to read: ")
    filename = filename.strip('"').strip("'")
    try:
        # Open and read the file using with open
        with open(filename, "r") as file:
            content = file.read()
        
        print(f"\n=== Contents of '{filename}' ===")
        print("-" * 40)
        print(content)
        print("-" * 40)
        
        # Count lines and words
        lines = content.split("\n")
        words = content.split()
        
        print(f"Lines: {len(lines)}")
        print(f"Words: {len(words)}")
        print(f"Characters: {len(content)}")
        
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found")
    except:
        print(f"Error: Cannot read '{filename}'")

def create_file():
    """Create a new text file"""
    filename = input("\nEnter new filename: ")
    
    print("\nEnter your text below.")
    print("(Press Enter twice to finish)")
    print("-" * 30)
    
    # Get text from user
    lines = []
    empty_count = 0
    
    while True:
        line = input()
        if line == "":
            empty_count += 1
            if empty_count == 2:
                break
        else:
            empty_count = 0
            lines.append(line)
    
    # Join all lines
    text = "\n".join(lines)
    
    # Save to file using with open
    try:
        with open(filename, "w") as file:
            file.write(text)
        
        print(f"\nFile '{filename}' created successfully!")
        
        # Show file info
        size = len(text)
        print(f"Size: {size} characters")
        
    except:
        print(f"Error: Cannot create '{filename}'")