Staqlt Dubai Food Supply Intel Scraper
Strategy

This scraper is designed for high-integrity procurement data. It handles dynamic price loading and localizes traffic to Dubai to avoid regional price discrepancies.

Execution

Scrape: Trigger the dubai_food_intel spider to crawl target suppliers.

Standardize: Use the normalizer.py to convert varied "Units of Measurement" into a standard format (KG, L, UNIT).

Compare: The output CSV is ready for ingestion into PowerBI or Tableau for 1-3 month interval trend analysis.

Setup

docker-compose up --build

Cron job configured for every 90 days.