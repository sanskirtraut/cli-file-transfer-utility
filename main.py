import os
import shutil

def print_menu():
    print("\n=== File Transfer Manager ===")
    print("1. Set source folder")
    print("2. Set destination folder")
    print("3. List source folder")
    print("4. Transfer single file")
    print("5. Transfer all files")
    print("6. View transfer history")
    print("7. Exit")

def display_menu():
    source_folder = None 
    destination_folder = None 
    file_name = None
    transfer_history = []

    print_menu()

    while True:
        selection = input("Enter Selection (1-7): ")
        if selection == "1":
            source_folder = input("enter source folder path: ")
            print("Setting source folder to: ", source_folder)

        elif selection == "2":
            destination_folder = input("enter destination folder path: ")
            print("Setting destination folder to: ", destination_folder)

        elif selection == "3":
            if source_folder is None:
                print("Source folder has not been set. ")
            elif os.path.isdir(source_folder):
                files = os.listdir(source_folder)
                for file in files:
                    print(file)
            else:
                print("Source folder does not exist")   

        elif selection == "4":
            if source_folder is None or destination_folder is None:
                print("Source folder and/or destination folder has not been set. ")
            else:
                file_name = input("enter file name to transfer: ")    
                src_file = os.path.join(source_folder, file_name) 
                if os.path.isfile(src_file) and os.path.isdir(destination_folder):
                    print("Transferring " + file_name + " to " + destination_folder)
                    dst_file = os.path.join(destination_folder, file_name)
                    shutil.copy2(src_file,dst_file)
                    transfer_history.append(f"Transferred '{file_name}' to '{destination_folder}'") 
                    print(f"Transferred: {file_name}")
                else:
                    print(f"File '{file_name}' and/or '{destination_folder}' does not exist.")

        elif selection == "5":
            if source_folder is None or destination_folder is None:
                print("Source folder and/or destination folder has not been set.")
            elif os.path.isdir(source_folder) and os.path.isdir(destination_folder):
                print("Transferring all files...")
                files = os.listdir(source_folder)
                for file in files:
                    src_file = os.path.join(source_folder, file)
                    if os.path.isfile(src_file):
                        dst_file = os.path.join(destination_folder, file)
                        shutil.copy2(src_file, dst_file)
                        transfer_history.append(f"Transferred '{file}' to '{destination_folder}'")
                        print(f"Transferred: {file}")
                    else:
                        print(f"Skipping '{file}' (not a file).")
            else:
                print("Source or destination folder does not exist.")

        elif selection == "6":
            print("\n=== Transfer History ===")
            if not transfer_history:
                print("No transfers recorded yet.")
            else:
                for entry in transfer_history:
                    print(entry)

        elif selection == "7":
            print("Goodbye")
            break
        else:
            print("Invalid choice. Please choose 1-7")

display_menu()
                      