import csv
from playwright.sync_api import sync_playwright


def run_quotes_scraper():
    """
    Scrapes all quotes and authors from quotes.toscrape.com
    handling pagination and saving results to a CSV file.
    """
    with sync_playwright() as p:
        # Launch browser in headless mode for production-ready scripts
        browser = p.chromium.launch(headless=True)
        context = browser.new_context()
        page = context.new_page()

        target_url = "https://quotes.toscrape.com/"
        print(f"Starting scraper on: {target_url}")
        page.goto(target_url)

        # Initialize CSV file
        output_file = "all_quotes.csv"
        with open(output_file, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["Quote", "Author"])  # Header row

            page_index = 1
            while True:
                print(f"Scraping Page {page_index}...")

                # Wait for content to load
                page.wait_for_selector(".quote")

                # Locate all quote containers
                quotes_elements = page.locator(".quote")
                count = quotes_elements.count()

                # Extract data from each element
                for i in range(count):
                    current_item = quotes_elements.nth(i)
                    quote_text = current_item.locator(".text").inner_text()
                    author_name = current_item.locator(".author").inner_text()

                    writer.writerow([quote_text, author_name])

                # Pagination Logic: Check for 'Next' button
                next_button = page.locator("li.next a")

                if next_button.count() > 0:
                    next_button.click()
                    page_index += 1
                else:
                    print(f"Scraping finished. Total pages processed: {page_index}")
                    print(f"Data saved to: {output_file}")
                    break

        browser.close()


if __name__ == "__main__":
    run_quotes_scraper()
