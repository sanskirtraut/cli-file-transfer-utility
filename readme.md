# File Transfer Manager (CLI)

A lightweight, interactive command-line utility built in Python to streamline local directory inspection, single-file routing, and bulk file transfers while preserving original file metadata.

## Features
* **Interactive CLI Menu:** Easy-to-navigate numbered menu for managing source and destination directories during an active session.
* **Defensive Path Validation:** Verifies directory and file existence prior to execution to prevent runtime errors and accidental data loss.
* **Metadata Preservation:** Utilizes `shutil.copy2` to retain file timestamps and permissions during single and batch transfers.
* **Subdirectory Protection:** Automatically detects and skips nested folders during batch operations so only regular files are transferred.
* **Session Audit Log:** Tracks all completed transfers in memory and displays a chronological history on demand.

---

## Prerequisites & Setup

### Requirements
* **Python 3.6+** (Uses only Python's built-in `os` and `shutil` standard libraries—no external packages required).

### Installation
1. Clone the repository to your local machine:
   ```bash
   git clone https://github.com/sanskirtraut/python-file-transfer-manager.git
   ```
2. Navigate into the project directory:
   ```bash
   cd python-file-transfer-manager
   ```
3. Run the application:
   ```bash
   python main.py
   ```
   *(Note: Replace `main.py` with `menu.py` if you kept the original filename.)*

---

## Menu Options

Once launched, you will be presented with the following 7 options:

| Option | Command | Description |
| :--- | :--- | :--- |
| **1** | **Set source folder** | Prompts for and stores the directory path where your target files are located. |
| **2** | **Set destination folder** | Prompts for and stores the directory path where files will be copied. |
| **3** | **List source folder** | Validates the source path and prints all items currently inside the directory. |
| **4** | **Transfer single file** | Prompts for a specific filename, validates both paths, copies the file to the destination, and logs the action. |
| **5** | **Transfer all files** | Iterates through the source folder, copies all regular files (skipping subfolders) to the destination, and logs each transfer. |
| **6** | **View transfer history** | Displays a chronological list of all files transferred during the current session. |
| **7** | **Exit** | Safely terminates the CLI session. |

---

## Example Usage

```text
=== File Transfer Manager ===
1. Set source folder
2. Set destination folder
3. List source folder
4. Transfer single file
5. Transfer all files
6. View transfer history
7. Exit
Enter Selection (1-7): 1
enter source folder path: C:\Users\sansc\Downloads\TransferProject\source
Setting source folder to:  C:\Users\sansc\Downloads\TransferProject\source

Enter Selection (1-7): 2
enter destination folder path: C:\Users\sansc\Downloads\TransferProject\destination
Setting destination folder to:  C:\Users\sansc\Downloads\TransferProject\destination

Enter Selection (1-7): 5
Transferring all files...
Transferred: notes.txt
Transferred: report.pdf

Enter Selection (1-7): 6

=== Transfer History ===
Transferred 'notes.txt' to 'C:\Users\sansc\Downloads\TransferProject\destination'
Transferred 'report.pdf' to 'C:\Users\sansc\Downloads\TransferProject\destination'
```