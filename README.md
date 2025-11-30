# Audible Library Exporter

A Python script that scrapes your personal Audible library and exports the metadata (Title, Author, Narrator, Runtime) into a clean CSV file.

Why this exists: I have over 200 books and wanted a quick way to get them into a spreadsheet/SQL database without manually copying and pasting.

## 🚀 Features
*   **Secure Manual Login**: The script launches a browser for you to log in manually. Your password is never saved, stored, or seen by the script.
*   **Auto-Pagination**: Automatically clicks "Next" through all pages of your library.
*   **CSV Export**: Generates a ready-to-use `my_audible_library.csv` file.
*   **Headless Mode Off**: You can see exactly what the bot is doing in real-time.

## 📋 Prerequisites
*   Python 3.8+
*   Playwright

## 🛠️ Installation

1.  Clone the repository (or download the files):
    ```bash
    git clone https://github.com/mnewsom99/audible-export.git
    cd audible-export
    ```

2.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```

3.  Install the browser binaries: (This is required for Playwright to control the browser)
    ```bash
    playwright install
    ```

## 🏃 How to Use

1.  Run the script:
    ```bash
    python scrape_audible.py
    ```

2.  **Login Manually**: A chromium browser window will open automatically. Navigate to the login screen and sign in with your Amazon/Audible credentials.

3.  **Hand over control**: Once you can see your library page with book covers, go back to your terminal/command prompt and press ENTER.

4.  **Wait**: The script will iterate through your pages. Do not close the browser window. When finished, it will save `my_audible_library.csv` in the project folder and close the browser.

## 📊 Output Format
The generated CSV will contain the following columns:
*   Title
*   Author
*   Narrator
*   Runtime
*   Date Added (if available in view)

## ⚠️ Disclaimer
This script is for personal data backup and educational purposes only. Please respect Audible's terms of service. Do not use this script to hammer their servers with rapid requests.

## License
MIT License

Copyright (c) 2025 Michael Newsom

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.