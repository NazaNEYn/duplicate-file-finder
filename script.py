import os

folders_to_skip = ["__pycache__", ".git", "node_modules"]

while True:

    folder_path = input(
        "Enter the **full, absolute** folder path (e.g., C:\\Users\\... or /home/user/...):\n"
    ).lower()

    if os.path.isdir(folder_path):
        print(f"'{folder_path}' is a directory.")
        break
    else:
        print(f"{folder_path} This is not a valid directory. Try again.")

files_dict = {}

for current_folder, subfolders, files in os.walk(folder_path):
    for folder in subfolders[:]:
        if folder in folders_to_skip:
            subfolders.remove(folder)
            # print(subfolder)

            for file in files:

                full_path = os.path.join(current_folder, file)

                if file in files_dict:
                    files_dict[file].append(full_path)
                else:
                    files_dict[file] = [full_path]
            # print(files)

duplicated_files = {}

for file_name, paths in files_dict.items():

    if len(paths) > 1:
        print(f"{file_name} ({len(paths)} copies):")
        duplicated_files[file_name] = paths

        for path in paths:
            print(f"  - {path}")
        print()


# F:\test
