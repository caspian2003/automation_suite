import os
import shutil

class FileOrganizer:
    def __init__(self, source, destination):
        self.source = source
        self.destination = destination

        self.categories = {
            "Images": [".jpg", ".png", ".jpeg"],
            "Documents": [".pdf", ".docx", ".txt"],
            "Videos": [".mp4", ".mkv"],
            "Code": [".py", ".js", ".html"]
        }

    def organize(self):
        for file in os.listdir(self.source):
            file_path = os.path.join(self.source, file)

            if os.path.isfile(file_path):
                ext = os.path.splitext(file)[1].lower()

                moved = False
                for category, extensions in self.categories.items():
                    if ext in extensions:
                        folder = os.path.join(self.destination, category)
                        os.makedirs(folder, exist_ok=True)

                        shutil.move(file_path, os.path.join(folder, file))
                        print(f"Moved {file} → {category}")
                        moved = True
                        break

                if not moved:
                    other = os.path.join(self.destination, "Others")
                    os.makedirs(other, exist_ok=True)
                    shutil.move(file_path, os.path.join(other, file))
                    print(f"Moved {file} → Others")