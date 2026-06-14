"""
File Organizer
---------------
A simple script that sorts files in a folder into subfolders
based on file type (Images, Documents, Videos, etc.) and/or
the date the file was last modified.

Beginner-friendly: each function does ONE small job, and the
main() function ties them together with simple menu choices.
"""

import os
import shutil
from datetime import datetime


# A dictionary that maps category names to lists of file extensions.
# Feel free to add more extensions or categories as you like.
FILE_CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp"],
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".xlsx", ".pptx", ".csv"],
    "Videos": [".mp4", ".mkv", ".mov", ".avi", ".wmv"],
    "Audio": [".mp3", ".wav", ".flac", ".aac", ".m4a"],
    "Archives": [".zip", ".rar", ".tar", ".gz", ".7z"],
    "Code": [".py", ".js", ".html", ".css", ".java", ".cpp", ".c", ".sol"],
}


def get_category(file_extension):
    """
    Given a file extension like '.jpg', return the category name
    it belongs to (e.g. 'Images'). If the extension isn't found
    in FILE_CATEGORIES, return 'Others'.
    """
    file_extension = file_extension.lower()

    for category, extensions in FILE_CATEGORIES.items():
        if file_extension in extensions:
            return category

    return "Others"


def get_date_folder(file_path):
    """
    Given a file path, return a folder name based on when the
    file was last modified, formatted as 'YYYY-MM'
    (e.g. '2026-06').
    """
    timestamp = os.path.getmtime(file_path)
    modified_date = datetime.fromtimestamp(timestamp)
    return modified_date.strftime("%Y-%m")


def create_folder(folder_path):
    """
    Create a folder at folder_path if it doesn't already exist.
    Does nothing if the folder is already there.
    """
    if not os.path.exists(folder_path):
        os.makedirs(folder_path)


def move_file(file_path, destination_folder):
    """
    Move a single file into destination_folder.
    Creates destination_folder first if it doesn't exist.
    """
    create_folder(destination_folder)

    file_name = os.path.basename(file_path)
    destination_path = os.path.join(destination_folder, file_name)

    shutil.move(file_path, destination_path)


def organize_by_type(source_folder):
    """
    Go through every file in source_folder and move it into a
    subfolder named after its category (Images, Documents, etc.).
    """
    for file_name in os.listdir(source_folder):
        file_path = os.path.join(source_folder, file_name)

        # Skip folders — we only want to move files
        if not os.path.isfile(file_path):
            continue

        _, extension = os.path.splitext(file_name)
        category = get_category(extension)
        destination_folder = os.path.join(source_folder, category)

        move_file(file_path, destination_folder)
        print(f"Moved '{file_name}' -> {category}/")


def organize_by_date(source_folder):
    """
    Go through every file in source_folder and move it into a
    subfolder named after the month it was last modified
    (e.g. '2026-06').
    """
    for file_name in os.listdir(source_folder):
        file_path = os.path.join(source_folder, file_name)

        if not os.path.isfile(file_path):
            continue

        date_folder = get_date_folder(file_path)
        destination_folder = os.path.join(source_folder, date_folder)

        move_file(file_path, destination_folder)
        print(f"Moved '{file_name}' -> {date_folder}/")


def organize_by_type_and_date(source_folder):
    """
    Go through every file in source_folder and move it into a
    subfolder structured as Category/YYYY-MM/
    (e.g. Images/2026-06/photo.jpg).
    """
    for file_name in os.listdir(source_folder):
        file_path = os.path.join(source_folder, file_name)

        if not os.path.isfile(file_path):
            continue

        _, extension = os.path.splitext(file_name)
        category = get_category(extension)
        date_folder = get_date_folder(file_path)
        destination_folder = os.path.join(source_folder, category, date_folder)

        move_file(file_path, destination_folder)
        print(f"Moved '{file_name}' -> {category}/{date_folder}/")


def main():
    """
    The entry point of the program. Asks the user which folder
    to organize and how they'd like it organized, then runs the
    matching function.
    """
    print("=== Python File Organizer ===\n")

    folder = input("Enter the full path of the folder to organize: ").strip()

    if not os.path.isdir(folder):
        print("That folder doesn't exist. Please check the path and try again.")
        return

    print("\nHow would you like to organize the files?")
    print("1. By type (Images, Documents, Videos, etc.)")
    print("2. By date modified (e.g. 2026-06)")
    print("3. By type, then date (e.g. Images/2026-06)")

    choice = input("\nEnter 1, 2, or 3: ").strip()

    if choice == "1":
        organize_by_type(folder)
    elif choice == "2":
        organize_by_date(folder)
    elif choice == "3":
        organize_by_type_and_date(folder)
    else:
        print("Invalid choice. Please run the script again and enter 1, 2, or 3.")
        return

    print("\nDone! Your files have been organized.")


# This makes sure main() only runs when this file is executed directly,
# not when it's imported into another script.
if __name__ == "__main__":
    main()
