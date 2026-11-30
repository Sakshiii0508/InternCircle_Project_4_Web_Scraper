# InternCircle_Project_4_Web_Scraper
Python web scraper using Requests and BeautifulSoup to extract quotes, authors, and tags from multiple pages and save them in JSON and TXT files.
# Web Scraper for Headlines & Quotes

## Project Overview
This Python project uses Requests and BeautifulSoup to scrape quotes, authors, and tags from quotes.toscrape.com.

## Features
- Fetches webpage data using Requests.
- Extracts quotes, authors, and tags using BeautifulSoup.
- Scrapes multiple pages.
- Handles request errors.
- Saves extracted data in JSON and TXT files.
- Displays total quotes, most quoted author, and most common tag.

## Technologies Used
- Python
- Requests
- BeautifulSoup
- JSON

## Output
- quotes.json
- quotes.txt

## How to Run
1. Install the required libraries:
   `pip install requests beautifulsoup4`
2. Open scraper.py in Python IDLE.
3. Press F5 to run the program.

## Data Source
https://quotes.toscrape.com/

This website is designed for practising web scraping.
The program uses a timeout and a one-second delay between requests.
