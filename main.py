import os
import shutil
from tkinter import filedialog
from tkinter import messagebox
import tkinter as tk
from extensions import get_extension_to_folder


def organize_files(folder_path):
    if not folder_path:
        return

    files = [
        f
        for f in os.listdir(folder_path)
        if os.path.isfile(os.path.join(folder_path, f))
    ]

    if not files:
        messagebox.showinfo("Info", "No files found in the selected folder.")

        return

    organized_count = 0

    for file in files:
        _, extension = os.path.splitext(file)

        extension_lower = extension.lower()

        folder_name = get_extension_to_folder(extension_lower)

        destination = os.path.join(folder_path, folder_name)

        if not os.path.exists(destination):
            os.mkdir(destination)

        source = os.path.join(folder_path, file)

        try:
            shutil.move(source, destination)

            organized_count += 1
        except Exception as e:
            print(f"Error moving {file}: {e}")

    messagebox.showinfo(
        "Success", f"Organized {organized_count} files(s) successfully!"
    )


def main():
    root = tk.Tk()

    root.withdraw()

    folder_path = filedialog.askdirectory(title="Select folder to organize")

    if folder_path:
        organize_files(folder_path)

    else:
        messagebox.showinfo("Cancelled", "No folder selected. Operation cancelled.")


if __name__ == "__main__":
    main()
