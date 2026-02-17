from requests import get
from bs4 import BeautifulSoup
import csv


base_url = "https://books.toscrape.com/"
add_to_path = "catalogue"


with open("books_data.csv", "w", newline="") as file:
    url = base_url
    writer = csv.writer(file)
    writer.writerow(["Book Name", "Price", "Availability"])
    counter = 1
    while url:

        HTML_page = get(url)
        if HTML_page.status_code != 200:
            print("error in your URL")
            break

        page_soup = BeautifulSoup(HTML_page.text, "lxml")
        all_page_books = page_soup.find_all(
            "li", class_="col-xs-6 col-sm-4 col-md-3 col-lg-3"
        )

        for book in all_page_books:

            title = book.find("h3").find("a")["title"]
            price = (
                book.find("div", class_="product_price")
                .find("p", class_="price_color")
                .get_text()[2:]
            )
            availability = (
                book.find("div", class_="product_price")
                .find("p", class_="instock availability")
                .get_text()
                .strip()
            )
            writer.writerow([title, price, availability])
        try:
            next_btn_url = (
                page_soup.find("ul", class_="pager").find("li", class_="next").a["href"]
            )

            if add_to_path in next_btn_url:
                url = f"{base_url}{next_btn_url}"
            else:
                url = f"{base_url}{add_to_path}/{next_btn_url}"
            counter += 1
            print(f"Requesting Page {counter} ...")
        except:
            print("End Of Pages....")
            break
