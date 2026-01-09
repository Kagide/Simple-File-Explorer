import os

def start():
    """Start the file lister module"""
    print("\n=== FILE LISTER ===")
    
    # Ask for folder
    folder = input("Enter folder path (or press Enter for current folder): ")
    
    if folder == "":
        folder = "."
    else:
        # Remove quotes if user entered them
        folder = folder.strip('"').strip("'")
        
        # Handle Windows backslashes
        folder = folder.replace("\\", "/")
    
    try:
        # Get all items in folder
        all_items = os.listdir(folder)
        
        # Find which ones are files
        files = []
        for item in all_items:
            # Build the path correctly
            if folder == ".":
                full_path = item
            else:
                # Simple path joining
                full_path = folder + "/" + item
            
            # Check if it's a file
            if os.path.isfile(full_path):  
                files.append(item)
        
        if len(files) == 0:
            print(f"No files found in '{folder}'")
            return
        
        # Show all files
        print(f"\nFound {len(files)} files in '{folder}':")
        print("-" * 40)
        for i, file in enumerate(files, 1):
            print(f"{i}. {file}")
        
        # Ask for extension filter
        ext = input("\nFilter by extension (like txt, py, or press Enter for all): ")
        
        if ext != "":
            # Add dot if missing
            if not ext.startswith("."):
                ext = "." + ext
            
            # Show only files with this extension
            filtered = []
            for file in files:
                if file.endswith(ext):
                    filtered.append(file)
            
            if len(filtered) > 0:
                print(f"\nFiles with '{ext}' extension:")
                print("-" * 40)
                for i, file in enumerate(filtered, 1):
                    print(f"{i}. {file}")
            else:
                print(f"No files with '{ext}' extension found.")
                
    except FileNotFoundError:
        print(f"Error: Folder '{folder}' not found")
    except PermissionError:
        print(f"Error: No permission to access folder '{folder}'")
    except:
        print(f"Error: Cannot access folder '{folder}'")