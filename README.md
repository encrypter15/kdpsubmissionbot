# KDP Submission Bot

**Developer**: Encrypter15 (encrypter15@gmail.com)  
**License**: MIT  
**Version**: 1.0.0  
**Last Updated**: August 25, 2025

## Description

The KDP Submission Bot automates the process of submitting Kindle eBooks to Amazon Kindle Direct Publishing (KDP) using Playwright for browser automation. It handles login, metadata entry, manuscript and cover uploads, pricing, and final submission. The bot supports single or batch submissions via a command-line interface (CLI), making it ideal for scaling publishing workflows.

### Features
- Automates KDP eBook submission (login, metadata, uploads, pricing, submission).
- Supports single or multiple book submissions via CLI.
- Configurable via `config.yaml` for credentials and defaults.
- Metadata loaded from JSON files in `metadata/` directory.
- Uploads manuscript and cover files from `uploads/` directory.
- Modular design for easy maintenance and extension.

### Recent Changes
- **1.0.0 (2025-08-25)**: Initial release with Playwright-based automation, CLI for single/batch submissions, and support for metadata, uploads, and pricing.
- **1.0.1 (2025-08-26)**: Planned - Add retry logic for flaky uploads and UI errors.
- **1.0.2 (2025-08-27)**: Planned - Add logging and support for paperback submissions.

---

## Project Structure

```
kdpsubmissionbot/
├── main.py                    # Entry point and CLI handler
├── config.yaml               # Configuration for credentials and defaults
├── requirements.txt          # Python dependencies
├── metadata/                 # Book metadata JSON files
│   ├── book1.json
│   └── book2.json
├── uploads/                  # Manuscript and cover files
│   ├── book1_cover.pdf
│   └── book1_manuscript.docx
├── utils/                    # Utility modules
│   ├── browser.py            # Browser initialization
│   ├── kdp_steps.py         # KDP automation steps
│   └── metadata_loader.py   # Metadata loading
```

---

## Prerequisites

- **Python**: 3.8 or higher
- **Playwright**: For browser automation
- **PyYAML**: For parsing configuration files
- **KDP Account**: Valid Amazon KDP credentials
- **Files**:
  - Metadata JSON files in `metadata/` (e.g., `book1.json`)
  - Manuscript (`*.docx`) and cover (`*.pdf`) files in `uploads/`

---

## Installation

1. **Clone the Repository**:
   ```bash
   git clone https://github.com/encrypter15/kdpsubmissionbot
   cd kdpsubmissionbot
   ```

2. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   playwright install
   ```

3. **Configure `config.yaml`**:
   - Copy the example below and update with your KDP credentials:
     ```yaml
     credentials:
       email: "your_email@example.com"
       password: "yoursecurepassword"
     defaults:
       royalty: "70%"
       territories: "Worldwide"
       price: 3.99
     ```
   - **Security Note**: Do not commit `config.yaml` with real credentials. Use environment variables or a secrets manager in production.

4. **Prepare Metadata and Uploads**:
   - Place book metadata JSON files in `metadata/` (see example below).
   - Place manuscript (`book_id_manuscript.docx`) and cover (`book_id_cover.pdf`) files in `uploads/`.

   **Example `metadata/book1.json`**:
   ```json
   {
     "title": "Southern Hearts",
     "subtitle": "A Georgia Romance",
     "author": "Karen Gann",
     "description": "A heartwarming tale of love and resilience in rural Georgia.",
     "keywords": ["romance", "Georgia", "faith", "small town"],
     "categories": ["Fiction > Romance > Contemporary"],
     "series": {
       "name": "Georgia Love Stories",
       "volume": 1
     },
     "language": "English"
   }
   ```

---

## Usage

Run the bot via the command line using `main.py`. The CLI supports single or batch submissions, with optional headless mode for debugging.

### Commands
- **Single Book**:
  ```bash
  python main.py --books metadata/book1.json
  ```
- **Multiple Books**:
  ```bash
  python main.py --books metadata/book1.json,metadata/book2.json
  ```
- **All Books in `metadata/`**:
  ```bash
  python main.py --all
  ```
- **Visible Browser (Non-Headless)**:
  ```bash
  python main.py --books metadata/book1.json --headless=False
  ```
- **Custom Config**:
  ```bash
  python main.py --config custom_config.yaml --all
  ```

### Example
To submit `book1.json` with a visible browser:
```bash
python main.py --books metadata/book1.json --headless=False
```

---

## Development Notes

- **Developer**: Encrypter15 (encrypter15@gmail.com)
- **License**: MIT
- **Version**: 1.0.0
- **Dependencies** (see `requirements.txt`):
  - `playwright==1.47.0`: Browser automation
  - `pyyaml==6.0.2`: Configuration parsing
- **Assumptions**:
  - KDP selectors are based on `data-testid` attributes; update if UI changes.
  - No 2FA handling; assumes simple login. Add OTP logic if needed.
  - Pricing set for US market; extend for other currencies if required.
- **Testing**:
  - Run in non-headless mode (`--headless=False`) to verify selectors.
  - Use Playwright’s codegen for selector updates:
    ```bash
    playwright codegen https://kdp.amazon.com
    ```
- **Security**:
  - Store credentials securely (e.g., environment variables).
  - Avoid committing sensitive data to version control.
- **Future Enhancements**:
  - Add retry logic for uploads and UI errors.
  - Support paperback submissions.
  - Integrate logging for debugging.
  - Enable parallel processing for batch submissions.
  - Add CI/CD integration (e.g., GitHub Actions).

---

## Troubleshooting

- **UI Changes**: If KDP’s interface breaks selectors, use Playwright’s codegen or browser DevTools to update selectors in `utils/kdp_steps.py`.
- **Upload Failures**: Check file paths in `uploads/` and ensure files match the `book_id` (e.g., `book1_manuscript.docx`).
- **Login Issues**: Verify credentials in `config.yaml`. For 2FA, manual intervention or OTP handling is required.
- **Timeouts**: Adjust `timeout` values in `kdp_steps.py` for slow connections or uploads.

---

## Contributing

Contributions are welcome! Please:
1. Fork the repository: `https://github.com/encrypter15/kdpsubmissionbot`.
2. Create a feature branch (`git checkout -b feature/YourFeature`).
3. Commit changes (`git commit -m 'Add YourFeature'`).
4. Push to the branch (`git push origin feature/YourFeature`).
5. Open a pull request on GitHub.

Report issues or suggest features via GitHub Issues or email Encrypter15 (encrypter15@gmail.com).

---

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

---

## Contact

For questions or support, contact Encrypter15 at encrypter15@gmail.com or open an issue on [GitHub](https://github.com/encrypter15/kdpsubmissionbot).
