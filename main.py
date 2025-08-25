# main.py
# Developer: Encrypter15 (encrypter15@gmail.com)
# License: MIT
# Description: Entry point for the KDP Submission Bot, orchestrating book submission to Amazon KDP using Playwright. Handles CLI arguments for single or batch processing.
# Version: 1.0.0
# Recent Changes:
# - 1.0.0 (2025-08-25): Initial implementation with CLI support for single/multiple book submissions, integrating browser, metadata, and KDP steps.
# - 1.0.1 (2025-08-26): Planned - Add verbose mode for detailed output during submission.
# - 1.0.2 (2025-08-27): Planned - Integrate with CI/CD pipeline using environment variables for credentials.

import yaml
import argparse
import os
from utils.browser import launch_browser
from utils.kdp_steps import login_kdp, create_new_book, fill_metadata, upload_files, set_pricing, confirm_and_submit
from utils.metadata_loader import load_metadata

def process_book(book_file: str, config: dict, headless: bool = True):
    """
    Processes a single book submission to KDP.
    
    Args:
        book_file: Path to the book's metadata JSON file.
        config: Configuration dictionary from config.yaml.
        headless: Whether to run browser in headless mode.
    """
    book_id = os.path.basename(book_file).split('.')[0]  # e.g., 'book1' from 'book1.json'
    book = load_metadata(book_file)

    browser, context, page = launch_browser(headless=headless)
    try:
        login_kdp(page, config["credentials"]["email"], config["credentials"]["password"])
        create_new_book(page)
        fill_metadata(page, book)
        upload_files(page, book_id)
        set_pricing(page, config)
        confirm_and_submit(page)
        print(f"Book '{book['title']}' submitted successfully!")
    except Exception as e:
        print(f"Error submitting {book_id}: {str(e)}")
    finally:
        context.close()
        browser.close()

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="KDP Submission Bot")
    parser.add_argument("--books", type=str, help="Comma-separated list of metadata files (e.g., metadata/book1.json,metadata/book2.json)")
    parser.add_argument("--all", action="store_true", help="Process all books in metadata/ folder")
    parser.add_argument("--headless", action="store_true", help="Run in headless mode (default: True)")
    parser.add_argument("--config", type=str, default="config.yaml", help="Path to config.yaml")

    args = parser.parse_args()

    with open(args.config) as f:
        config = yaml.safe_load(f)

    if args.all:
        metadata_dir = "metadata"
        books = [os.path.join(metadata_dir, f) for f in os.listdir(metadata_dir) if f.endswith('.json')]
    elif args.books:
        books = args.books.split(',')
    else:
        print("Please specify --books or --all")
        exit(1)

    for book_file in books:
        process_book(book_file.strip(), config, headless=args.headless)
