# utils/kdp_steps.py
# Developer: Encrypter15 (encrypter15@gmail.com)
# License: MIT
# Description: Contains functions to automate KDP submission steps, including login, metadata entry, file uploads, pricing, and submission.
# Version: 1.0.0
# Recent Changes:
# - 1.0.0 (2025-08-25): Initial implementation covering login, book creation, metadata, uploads, pricing, and submission using Playwright.
# - 1.0.1 (2025-08-26): Planned - Add retry logic for handling transient UI errors (e.g., slow uploads).
# - 1.0.2 (2025-08-27): Planned - Add support for paperback submissions in addition to eBooks.

from playwright.sync_api import Page
import time
import os

def login_kdp(page: Page, email: str, password: str):
    """
    Logs into KDP with provided credentials.
    """
    page.goto("https://kdp.amazon.com/")
    page.click("text=Sign in")
    page.fill("input[name='email']", email)
    page.fill("input[name='password']", password)
    page.click("input[type='submit']")
    page.wait_for_load_state("networkidle")

def create_new_book(page: Page):
    """
    Initiates creation of a new Kindle eBook.
    """
    page.goto("https://kdp.amazon.com/bookshelf")
    page.click("text=Create")
    page.click("text=Kindle eBook")
    page.wait_for_load_state("networkidle")

def fill_metadata(page: Page, book: dict):
    """
    Fills KDP metadata fields using book JSON data.
    """
    page.wait_for_selector("text=Book Title", state="visible", timeout=30000)
    page.fill("[data-testid='title-input']", book["title"])
    if "subtitle" in book:
        page.fill("[data-testid='subtitle-input']", book["subtitle"])
    page.fill("[data-testid='author-input']", book["author"])
    page.fill("[data-testid='description-textarea']", book["description"])

    keywords = book.get("keywords", [])
    for i, keyword in enumerate(keywords[:7]):
        page.fill(f"[data-testid='keyword-input-{i+1}']", keyword)

    categories = book.get("categories", [])
    for i, category in enumerate(categories[:2]):
        page.click(f"[data-testid='category-button-{i+1}']")
        page.wait_for_selector("[data-testid='category-modal']", state="visible")
        category_path = category.split(" > ")
        for part in category_path:
            page.click(f"text={part}")
            time.sleep(0.5)
        page.click("[data-testid='category-confirm']")

    if "series" in book:
        page.click("[data-testid='series-checkbox']")
        page.fill("[data-testid='series-name-input']", book["series"]["name"])
        page.fill("[data-testid='series-volume-input']", str(book["series"]["volume"]))

    page.select_option("[data-testid='language-select']", book["language"])
    time.sleep(1)
    page.click("[data-testid='save-continue-button']")
    page.wait_for_load_state("networkidle")

def upload_files(page: Page, book_id: str, uploads_dir: str = "uploads"):
    """
    Uploads manuscript and cover files.
    """
    page.wait_for_selector("text=Manuscript", state="visible", timeout=30000)
    manuscript_path = os.path.abspath(f"{uploads_dir}/{book_id}_manuscript.docx")
    page.locator("[data-testid='manuscript-upload-input']").set_input_files(manuscript_path)
    page.wait_for_selector("text=Manuscript uploaded successfully", timeout=120000)

    cover_path = os.path.abspath(f"{uploads_dir}/{book_id}_cover.pdf")
    page.locator("[data-testid='cover-upload-input']").set_input_files(cover_path)
    page.wait_for_selector("text=Cover uploaded successfully", timeout=120000)

    time.sleep(1)
    page.click("[data-testid='save-continue-button']")
    page.wait_for_load_state("networkidle")

def set_pricing(page: Page, config: dict):
    """
    Sets pricing, royalties, and territories.
    """
    page.wait_for_selector("text=Pricing", state="visible", timeout=30000)
    page.select_option("[data-testid='territories-select']", config["defaults"]["territories"])
    royalty_option = config["defaults"]["royalty"]
    if royalty_option == "70%":
        page.click("[data-testid='royalty-70-radio']")
    else:
        page.click("[data-testid='royalty-35-radio']")
    page.fill("[data-testid='price-input-us']", str(config["defaults"]["price"]))
    time.sleep(1)
    page.click("[data-testid='save-continue-button']")
    page.wait_for_load_state("networkidle")

def confirm_and_submit(page: Page):
    """
    Confirms and submits the book for review.
    """
    page.wait_for_selector("text=Publish Your Kindle eBook", state="visible", timeout=30000)
    page.click("[data-testid='publish-button']")
    page.wait_for_selector("text=Your book is now in review", timeout=60000)
