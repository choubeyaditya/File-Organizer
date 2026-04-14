import os
import shutil
import argparse
import logging

logging.basicConfig(
    filename = "Organizer.log",
    level = logging.info,
    format = "%(asctime)s - %(levelname)s - %(message)s"
)

parser = argparse.ArgumentParser(discription = "File Orginizer Script")
parser.add_argument(
    "path",
    help = "Path of the folder you want to organize"
)

args = parser.parse_args()
folder_path = args.path

if not os.path.exists(folder_path):
    print("Invalid path! Please enter a valid folder")
    exit()

print(f"Organizing folder: {folder_path}")

file_type = {
    "Documents": [".pdf", ".txt", ".docx", ".ppt"],
    "Images": [".jpeg", ".jpg", ".png", ".gif"],
    "Audio": [".mp3", ".wav"],
    "Video": [".mp4", ".mkv", ".avi"]
}

for file in os.listdir(folder_path):
    file_path = os.path.join(folder_path, file)

    if os.path.isfile(file_path):
        _, ext = os.path.splitext(file)
        moved = False

        for category, extensions in file_type.items():
            if ext.lower() in extensions:
                category_folder = os.path.join(folder_path, category)

                if not os.path.exists(category_folder):
                    os.makedirs(category_folder)
                
                new_file_name = file
                count = 1

                while os.path.exists(os.path.join(category_folder, new_file_name)):
                    new_file_name = f"{new_file_name}_{count}{ext}"
                    count += 1

                try:
                    shutil.move(file_path, os.path.join(category_folder, file))
                    logging.info(f"Moved {file} → {category}")
                except Exception as e:
                    logging.error(f"Error moving {file}: {e}")

                moved = True
                break

        if not moved:
            other_folder = os.path.join(folder_path, "Others")

            if not os.path.exists(other_folder):
                os.makedirs(other_folder)
            
            new_file_name = file
            count = 1

            while os.path.exists(os.path.join(other_folder, new_file_name)):
                new_file_name = f"{new_file_name}_{count}{ext}"
                count += 1

            try:
                shutil.move(file_path, os.path.join(other_folder, file))
                logging.info(f"Moved {file} → Others")
            except Exception as e:
                logging.error(f"Error moving {file}: {e}")