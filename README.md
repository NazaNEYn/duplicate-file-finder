# Duplicate File Finder

This is a simple Python utility designed to scan a specified directory path for files that share the exact same name, helping to identify potential duplicates across your file system. The program utilizes a **Tkinter** graphical user interface (GUI) for easy input and result viewing.


## Features

* **GUI Interface:** Easy input of the target directory path using a simple graphical window.
* **Recursive Scan:** Uses `os.walk` to traverse all subdirectories under the given path.
* **Folder Skipping:** Automatically ignores common non-essential folders like `__pycache__`, `.git`, and `node_modules`.
* **Detailed Output:** Clearly lists the file name and the absolute paths where its copies were found.

## Core Components

The core logic of this utility is contained within the `run_scan()` function, which is executed upon button press.

* **Input:** Path is retrieved from the Tkinter `Entry` widget.
* **Scanning:** The program iterates through the directory structure using `os.walk(folder_path)`.
* **Duplicate Detection:** Duplicates are detected by building a dictionary (`files_dict`) where the key is the file name and the value is a list of all found paths. Files with lists containing more than one path are reported as duplicates.
