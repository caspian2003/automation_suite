# 🚀 Automation Suite (Basic Version)

## 📌 Overview

This project is a **Basic Automation Suite** that includes:

* 📁 File Organizer (Automatic file sorting)
* 🌐 Simple Web Scraper (Extracts data from websites)

It is designed to improve productivity by automating repetitive tasks like organizing files and collecting web data.

---

## 🎯 Features

### 📁 File Organizer

* Automatically sorts files into categories:

  * Images
  * Documents
  * Videos
  * Code
  * Others
* Uses file extensions for classification
* Creates folders automatically
* Handles unknown file types

### 🌐 Web Scraper

* Extracts titles from a website
* Uses `requests` and `BeautifulSoup`
* Simple and beginner-friendly implementation

---

## 🛠️ Technologies Used

* Python 🐍
* OS Module
* Shutil Module
* Requests
* BeautifulSoup (bs4)

---

## 📂 Project Structure

```
automation_suite/
│
├── main.py                # Main program
├── file_organizer.py     # File organization logic
├── web_scraper.py        # Web scraping logic
├── requirements.txt      # Dependencies
├── test_files/           # Input files folder
├── organized_files/      # Output folder (auto-created)
```

---

## ⚙️ Installation & Setup

### Step 1: Clone Repository

```bash
git clone https://github.com/your-username/automation_suite.git
cd automation_suite
```

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

OR manually:

```bash
pip install requests beautifulsoup4
```

---

## ▶️ How to Run

### Step 1: Create Input Folder

Create a folder named:

```
test_files
```

Add some files:

* image.jpg
* document.pdf
* video.mp4

---

### Step 2: Run the Program

```bash
python main.py
```

---

## ✅ Expected Output

### 📁 File Organizer

* Files are automatically moved to:

```
organized_files/
├── Images/
├── Documents/
├── Videos/
├── Code/
└── Others/
```

### 🌐 Web Scraper

* Displays extracted titles from the website:

```
1. Title One
2. Title Two
3. Title Three
```

---

## 💡 Example Use Cases

* Organizing messy Downloads folder
* Sorting project files automatically
* Extracting headlines from websites
* Learning basic automation concepts

---

## ⚠️ Notes

* Ensure `test_files` folder exists before running
* Internet connection required for web scraping
* Works on Windows, Linux, and Mac

---

## 🚀 Future Improvements

* Add GUI using Tkinter
* Add scheduling (automatic runs)
* Improve scraper (links, data export)
* Add logging system

---

## 📜 License

This project is for educational purposes.

---

## 👨‍💻 Author

**Shashikanth**
B.Tech Student | Python Learner | Future ML Engineer 🚀
