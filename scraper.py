
import requests
import json
import time
from bs4 import BeautifulSoup
from collections import Counter

# Website URL
BASE_URL = "https://quotes.toscrape.com"

# User-Agent header
HEADERS = {
    "User-Agent": "InternCircle-learning-project (student scraper)"
}


# Function to scrape quotes from multiple pages
def scrape_quotes():

    url = BASE_URL + "/"
    quotes = []

    while url:

        try:
            print("Scraping:", url)

            response = requests.get(
                url,
                headers=HEADERS,
                timeout=10
            )

            response.raise_for_status()

            soup = BeautifulSoup(
                response.text,
                "html.parser"
            )

            # Extract all quotes
            for quote in soup.select("div.quote"):

                text_element = quote.select_one("span.text")
                author_element = quote.select_one("small.author")

                # Check elements before extracting text
                if text_element and author_element:

                    quote_data = {
                        "text": text_element.get_text(strip=True),
                        "author": author_element.get_text(strip=True),
                        "tags": [
                            tag.get_text(strip=True)
                            for tag in quote.select("a.tag")
                        ]
                    }

                    quotes.append(quote_data)

            # Find next page
            next_page = soup.select_one("li.next a")

            if next_page:
                url = BASE_URL + next_page["href"]
            else:
                url = None

            # Polite delay between requests
            if url:
                time.sleep(1)

        except requests.exceptions.RequestException as e:
            print("Error while fetching webpage:", e)
            break

    return quotes


# Function to save quotes in JSON
def save_json(quotes):

    with open("quotes.json", "w", encoding="utf-8") as file:

        json.dump(
            quotes,
            file,
            indent=2,
            ensure_ascii=False
        )

    print("Quotes saved in quotes.json")


# Function to save quotes in TXT
def save_text(quotes):

    with open("quotes.txt", "w", encoding="utf-8") as file:

        for index, quote in enumerate(quotes, start=1):

            file.write(f"Quote {index}\n")
            file.write("Text: " + quote["text"] + "\n")
            file.write("Author: " + quote["author"] + "\n")
            file.write("Tags: " + ", ".join(quote["tags"]) + "\n")
            file.write("-" * 60 + "\n")

    print("Quotes saved in quotes.txt")


# Function to display summary
def display_summary(quotes):

    if not quotes:
        print("No quotes found.")
        return

    author_count = Counter(
        quote["author"] for quote in quotes
    )

    tag_count = Counter(
        tag
        for quote in quotes
        for tag in quote["tags"]
    )

    print("\n========== SCRAPING SUMMARY ==========")

    print("Total quotes collected:", len(quotes))

    if author_count:
        most_quoted_author = author_count.most_common(1)[0]
        print(
            "Most quoted author:",
            most_quoted_author[0],
            "-",
            most_quoted_author[1],
            "quotes"
        )

    if tag_count:
        common_tag = tag_count.most_common(1)[0]
        print(
            "Most common tag:",
            common_tag[0],
            "-",
            common_tag[1],
            "times"
        )

    print("======================================")


# Main function
def main():

    print("===================================")
    print(" WEB SCRAPER FOR QUOTES")
    print("===================================")

    quotes = scrape_quotes()

    if quotes:

        save_json(quotes)

        save_text(quotes)

        display_summary(quotes)

        print("\nScraping completed successfully!")

    else:
        print("No data collected. Please try again.")


# Program execution
if __name__ == "__main__":
    main()
