import file_lister
import file_reader
import file_deleter

def main():
    """Main function to run the modules"""
    print("=== SIMPLE FILE EXPLORER ===")
    print("A basic tool to work with files")

    while True:
        print("="* 40)
        print("MAIN MENU")
        print("=" * 40)
        print("1. List and filter files")
        print("2. Read and create files")  
        print("3. Delete files")
        print("4. Exit")
        print("-" * 40)

        choice = input("Enter your choice (1-4): ")

        if choice == "1":
            file_lister.start()
        elif choice == "2":
            file_reader.start()
        elif choice == "3":
            file_deleter.start()
        elif choice == "4":
            print("\nGoodbye!")
            break
        else:
            print("Please enter 1, 2, 3, or 4")

        if choice != "4":
            input("\nPress Enter to continue...")
            
if __name__ == "__main__":
    main()