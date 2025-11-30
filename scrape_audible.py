from playwright.sync_api import sync_playwright
import csv
import time
import re

def scrape_audible_library():
    with sync_playwright() as p:
        # Launch browser (headless=False so user can see and log in)
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        # Navigate to Audible Library
        print("Navigating to Audible Library...")
        page.goto("https://www.audible.com/library")

        # Wait for user to log in
        print("Please log in to your Audible account in the browser window.")
        input("Once you are logged in and can see your library, press Enter in this terminal to continue...")

        print(f"Current URL after user input: {page.url}")
        
        # Give it a moment to settle
        time.sleep(3)

        # Retry loop for initial state
        max_retries = 3
        for i in range(max_retries):
            try:
                if "audible.com/library" not in page.url:
                     print("Not on library page, navigating...")
                     page.goto("https://www.audible.com/library")
                     page.wait_for_load_state("domcontentloaded")
                
                # Check for content
                if page.query_selector("div.adbl-library-content-main"):
                     print("Library content found. Proceeding...")
                     break
                else:
                     print("Library content not found yet, waiting...")
                     time.sleep(2)
            except Exception as e:
                print(f"State check failed (attempt {i+1}/{max_retries}): {e}")
                time.sleep(2)
        
        print("Starting scrape...")

        print("Starting scrape...")
        
        books = []
        page_num = 1
        
        while True:
            print(f"Scraping page {page_num}...")
            
            # Wait for library content to load
            try:
                # Try a more generic wait first
                page.wait_for_load_state("domcontentloaded")
                # Just wait a bit for JS to render
                time.sleep(5)
                
                # Check if we can find the specific container, if not, dump HTML
                if not page.query_selector("div.adbl-library-content-main"):
                     print("Warning: 'div.adbl-library-content-main' not found.")
            except:
                pass
            
            # Save HTML for inspection
            with open("debug_page.html", "w", encoding="utf-8") as f:
                f.write(page.content())
            print("Saved page HTML to 'debug_page.html'.")

            # Get all book rows
            rows = page.query_selector_all("div[id^='adbl-library-content-row']")
            
            if not rows:
                rows = page.query_selector_all("li.productListItem")
            
            if not rows:
                print("No books found on this page.")
            
            for row in rows:
                try:
                    # Extract Title
                    title_el = row.query_selector("span.bc-size-headline3")
                    if not title_el:
                        title_el = row.query_selector("a.bc-link[id^='title']")
                    title = title_el.inner_text().strip() if title_el else "N/A"
                    
                    # Extract Author
                    author_el = row.query_selector("span.authorLabel > a")
                    if not author_el:
                         author_el = row.query_selector("a.bc-link[href*='author']")
                    author = author_el.inner_text().strip() if author_el else "N/A"
                    
                    # Extract Narrator
                    narrator_el = row.query_selector("span.narratorLabel > a")
                    if not narrator_el:
                        narrator_el = row.query_selector("a.bc-link[href*='narrator']")
                    narrator = narrator_el.inner_text().strip() if narrator_el else "N/A"
                    
                    # Extract Runtime and Date from text
                    row_text = row.inner_text()
                    
                    # Runtime regex (e.g., "12h 6m", "5h", "30m")
                    runtime = "N/A"
                    runtime_match = re.search(r'(\d+\s*h\s*\d+\s*m|\d+\s*h|\d+\s*m)', row_text, re.IGNORECASE)
                    if runtime_match:
                        runtime = runtime_match.group(0).strip()
                    
                    # Date Added regex (e.g., "11-30-24", "Nov 30, 2024")
                    # It seems Date Added might not be visible in this view, but let's try common formats
                    date_added = "N/A"
                    date_match = re.search(r'(\d{2}-\d{2}-\d{2,4})', row_text)
                    if date_match:
                        date_added = date_match.group(0).strip()
                    
                    books.append({
                        "Title": title,
                        "Author": author,
                        "Narrator": narrator,
                        "Runtime": runtime,
                        "Date Added": date_added
                    })
                    
                except Exception as e:
                    print(f"Error parsing row: {e}")
                    continue

            # Pagination
            # Look for 'Next' button
            # Selector: span.nextButton:not(.bc-button-disabled)
            next_button = page.query_selector("span.nextButton:not(.bc-button-disabled)")
            
            if next_button:
                print("Clicking Next...")
                next_button.click()
                page.wait_for_timeout(3000) # Wait for page load
                page_num += 1
            else:
                print("No 'Next' button found or it is disabled. Stopping.")
                break

        # Save to CSV
        with open('my_audible_library.csv', 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=["Title", "Author", "Narrator", "Runtime", "Date Added"])
            writer.writeheader()
            writer.writerows(books)
            
        print(f"Successfully exported {len(books)} books to my_audible_library.csv")
        
        browser.close()

if __name__ == "__main__":
    scrape_audible_library()
