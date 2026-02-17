# 📚 Books to Scrape — Web Scraper

A Python web scraper that collects book data (title, price, and availability) from [books.toscrape.com](https://books.toscrape.com/) and exports it to a CSV file.

---

## 📋 Features

- Scrapes all paginated pages automatically
- Extracts book title, price, and availability for every listing
- Saves results to a structured `books_data.csv` file

---

## 🛠️ Requirements

- Python 3.x
- [requests](https://pypi.org/project/requests/)
- [BeautifulSoup4](https://pypi.org/project/beautifulsoup4/)
- [lxml](https://pypi.org/project/lxml/)

Install all dependencies with:

```bash
pip install requests beautifulsoup4 lxml
```

---

## 🚀 Usage

1. Clone this repository:

```bash
git clone https://github.com/ThisIsHegazi/web_scrape.git
cd web_scrape
```

2. Run the script:

```bash
python scraper.py
```

3. Once complete, a `books_data.csv` file will be created in the same directory.

---

## 📄 Output

The CSV file contains the following columns:

| Column | Description |
|---|---|
| `Book Name` | Full title of the book |
| `Price` | Price in GBP (£) |
| `Availability` | Stock status (e.g. "In stock") |

**Example:**

```
Book Name,Price,Availability
A Light in the Attic,51.77,In stock
Tipping the Velvet,53.74,In stock
Soumission,50.10,In stock
...
```

---

## ⚙️ How It Works

1. Sends a GET request to the base URL.
2. Parses the HTML response using BeautifulSoup with the `lxml` parser.
3. Extracts the title, price, and availability for each book on the page.
4. Detects the "next" pagination button and constructs the correct URL for the following page.
5. Repeats until no further pages are found, then exits cleanly.

---

## ⚠️ Notes

- This scraper is intended for use with [books.toscrape.com](https://books.toscrape.com/), a sandbox site built specifically for practicing web scraping. It is **not** intended for scraping real or production websites without permission.
- Be respectful of a site's `robots.txt` and terms of service before scraping.

---

## 📁 Project Structure

```
.
├── scraper.py        # Main scraper script
├── books_data.csv    # Output file (generated on run)
└── README.md
```

---


