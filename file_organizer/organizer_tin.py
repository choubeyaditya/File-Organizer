import os
import shutil
import logging
import tkinter as tk
from tkinter import filedialog, messagebox

# -------------------- Logging Setup --------------------
logging.basicConfig(
    filename="organizer.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# -------------------- File Categories --------------------
file_type = {
    "Documents": [".pdf", ".txt", ".docx", ".ppt"],
    "Images": [".jpeg", ".jpg", ".png", ".gif"],
    "Audio": [".mp3", ".wav"],
    "Video": [".mp4", ".mkv", ".avi"]
}

# -------------------- Global Variable --------------------
folder_path = ""

# -------------------- Select Folder --------------------
def select_folder():
    global folder_path
    folder_path = filedialog.askdirectory()
    label.config(text=f"Selected: {folder_path}")

# -------------------- Organize Function --------------------
def organize_files():
    if not folder_path:
        messagebox.showerror("Error", "Please select a folder first!")
        return

    for file in os.listdir(folder_path):
        file_path = os.path.join(folder_path, file)

        if os.path.isfile(file_path):
            name, ext = os.path.splitext(file)
            moved = False

            for category, extensions in file_type.items():
                if ext.lower() in extensions:
                    category_folder = os.path.join(folder_path, category)

                    if not os.path.exists(category_folder):
                        os.makedirs(category_folder)

                    # Handle duplicate files
                    new_file_name = file
                    count = 1

                    while os.path.exists(os.path.join(category_folder, new_file_name)):
                        new_file_name = f"{name}_{count}{ext}"
                        count += 1

                    try:
                        destination = os.path.join(category_folder, new_file_name)
                        shutil.move(file_path, destination)
                        logging.info(f"Moved {file} → {category}/{new_file_name}")
                    except Exception as e:
                        logging.error(f"Error moving {file}: {e}")

                    moved = True
                    break

            # If file type not matched
            if not moved:
                other_folder = os.path.join(folder_path, "Others")

                if not os.path.exists(other_folder):
                    os.makedirs(other_folder)

                new_file_name = file
                count = 1

                while os.path.exists(os.path.join(other_folder, new_file_name)):
                    new_file_name = f"{name}_{count}{ext}"
                    count += 1

                try:
                    destination = os.path.join(other_folder, new_file_name)
                    shutil.move(file_path, destination)
                    logging.info(f"Moved {file} → Others/{new_file_name}")
                except Exception as e:
                    logging.error(f"Error moving {file}: {e}")

    messagebox.showinfo("Success", "Files organized successfully!")

# -------------------- GUI Setup --------------------
root = tk.Tk()
root.title("File Organizer")
root.geometry("400x200")

label = tk.Label(root, text="No folder selected")
label.pack(pady=10)

btn_select = tk.Button(root, text="Select Folder", command=select_folder)
btn_select.pack(pady=10)

btn_run = tk.Button(root, text="Organize Files", command=organize_files)
btn_run.pack(pady=10)

# -------------------- Run App --------------------
root.mainloop()