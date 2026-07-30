# Book Scraper

A Scrapy-based web scraper that extracts book data (title, price, rating, stock status) from [books.toscrape.com](https://books.toscrape.com), a practice scraping site.

## What it does
- Crawls all ~1000 books across 50 pages
- Extracts: title, price, rating, stock availability
- Saves output to CSV

## How to run
\```bash
pip install -r requirements.txt
cd bookscraper
scrapy crawl bookspider -O books.csv
\```

## Tech used
- Python
- Scrapy