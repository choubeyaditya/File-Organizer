# File-Organizer
# 📁 File Organizer — Python GUI Automation Tool

A Python-based file organizer with a simple graphical interface that automatically sorts files into categorized folders based on their file types. The tool helps maintain a clean and structured directory with minimal user effort.

---

## 🚀 Overview

Managing files manually can be time-consuming and inefficient, especially when dealing with mixed file types in a single folder.

This project provides an automated solution with a user-friendly GUI, allowing users to select a folder and organize files instantly.

---

## ✨ Features

* 🖥️ **Graphical User Interface (GUI)** using Tkinter
* 📂 **Automatic file organization** based on file extensions
* 🧠 **Smart categorization** (Documents, Images, Audio, Video, Others)
* 🔁 **Duplicate file handling** (auto-renaming with counters)
* 📝 **Logging system** to track file operations (`organizer.log`)
* ⚡ **One-click execution** for fast processing

---

## 🧱 Tech Stack

* **Language:** Python
* **Libraries Used:**

  * `os` — file and directory operations
  * `shutil` — file movement
  * `logging` — tracking operations and errors
  * `tkinter` — GUI interface

---

## ⚙️ How It Works

1. User selects a folder using the GUI
2. The program scans all files in the directory
3. Files are categorized based on extensions:

   * Documents → `.pdf`, `.txt`, `.docx`, `.pptx`
   * Images → `.jpg`, `.png`, `.gif`, etc.
   * Audio → `.mp3`, `.wav`
   * Video → `.mp4`, `.mkv`, `.avi`
4. Files are moved into corresponding folders
5. Duplicate file names are handled automatically
6. All actions are logged for tracking and debugging

---

## 📁 Example Structure

**Before:**

```
Downloads/
│── file.pdf
│── image.jpg
│── song.mp3
│── video.mp4
```

**After:**

```
Downloads/
│── Documents/
│── Images/
│── Audio/
│── Video/
│── Others/
```

---

## 🏁 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/file-organizer.git
cd file-organizer
```

### 2. Run the Application

```bash
python main.py
```

### 3. Usage

* Click **"Select Folder"**
* Choose the directory you want to organize
* Click **"Organize Files"**

---

## 📌 Project Highlights

* Combines **automation + GUI + logging** in one project
* Demonstrates practical use of Python standard libraries
* Handles real-world problems like duplicate files and file clutter
* Easily extendable with new features

---

## 🔮 Future Improvements

* Command-line interface (CLI) support
* Scheduled automation
* File type customization via UI
* Duplicate file detection (content-based)

---

## 📊 Project Status

✅ Completed
🚀 Ready for enhancements

---

## ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub!

