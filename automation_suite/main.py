import os
from file_organizer import FileOrganizer
from web_scraper import SimpleScraper

# Create folder if not exists
source_folder = "test_files"
destination_folder = "organized_files"

os.makedirs(source_folder, exist_ok=True)

organizer = FileOrganizer(source_folder, destination_folder)
organizer.organize()

scraper = SimpleScraper()
scraper.scrape_titles("https://news.ycombinator.com/")