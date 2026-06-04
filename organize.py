import os
import shutil
from pathlib import Path

Directories = { # Dictionary of all file types and their respective folders to be sorted to
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg"],
    "Documents": [".pdf", ".docx", ".txt", ".xlsx", ".pptx", ".csv"],
    "Videos": [".mp4", ".mov", ".avi", ".mkv"],
    "Audio": [".mp3", ".wav", ".flac", ".aac"],
    "Archives": [".zip", ".rar", ".tar", ".gz", ".7z"],
    "Scripts": [".py", ".js", ".html", ".css", ".sh"]
}


def organizeFolder(target_directory): # File moving function
    targetPath = Path(target_directory)

    if not target_directory: # Returns an error if the directory path does not exist
        print(f"Error: The path {target_directory} does not exist.")

    print(f"Organizing files in: {targetPath.resolve()}")
    movedCount = 0

    for item in targetPath.iterdir(): # For loop checking every file within the folder
        if item.is_dir(): # Skips folders when organizing
            continue

        fileExtention = item.suffix.lower()

        for category, extensions in Directories.items(): # Checks if the file suffix is in the dictionary
            if fileExtention in extensions:
                destination = targetPath / category

                destination.mkdir(exist_ok=True) # Creates the folder if it does not exist

                try:
                    shutil.move(str(item), str(destination / item.name)) # Moves the file
                    print(f"Moved: {item.name} -> {category}")
                    movedCount += 1
                except Exception as e:
                    print(f"Failed to move {item.name}: {e}")

                break

        if fileExtention not in extensions: # If not in any of the preset categories, create a new "Others" folder
            otherFolder = targetPath / "Others"
            otherFolder.mkdir(exist_ok=True)
            try:
                shutil.move(str(item), str(otherFolder / item.name))
                print(f"Moved: {item.name} -> {otherFolder}")
                movedCount += 1
            except Exception as e:
                print(f"Failed to move {item.name}: {e}")

    print(f"Done! Successfully organized {movedCount} files!!")

userPath = input("Enter the path of the folder to organize: ").strip()
organizeFolder(userPath)