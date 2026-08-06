# Program 1: Web Scraper - Extract Quotes

'''import requests
from bs4 import BeautifulSoup

url = "https://quotes.toscrape.com/"

response = requests.get(url)

if response.status_code == 200:
    print("Website Loaded Successfully\n")

    soup = BeautifulSoup(response.text, "html.parser")

    quotes = soup.find_all("span", class_="text")

    for quote in quotes:
        print(quote.text)

else:
    print("Failed to load website")'''


# Program 2: Web Scraper - Extract Book Titles

'''import requests
from bs4 import BeautifulSoup

url = "https://books.toscrape.com/"

response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

books = soup.find_all("h3")

for book in books:
    print(book.a["title"])'''

# Program 3: Web Scraper - Extract Book Titles and Prices

'''import requests
from bs4 import BeautifulSoup

url = "https://books.toscrape.com/"

response = requests.get(url)

if response.status_code == 200:

    soup = BeautifulSoup(response.text, "html.parser")

    books = soup.find_all("article", class_="product_pod")

    for book in books:

        title = book.h3.a["title"]

        price = book.find("p", class_="price_color").text

        print("Book:", title)
        print("Price:", price)
        print("-" * 40)

else:
    print("Failed")'''

# Program 4: Web Scraper - Extract Quotes and Authors

'''import requests
from bs4 import BeautifulSoup

url = "https://quotes.toscrape.com/"

response = requests.get(url)

if response.status_code == 200:

    soup = BeautifulSoup(response.text, "html.parser")

    quotes = soup.find_all("div", class_="quote")

    for quote in quotes:

        text = quote.find("span", class_="text").text

        author = quote.find("small", class_="author").text

        print("Quote :", text)
        print("Author:", author)
        print("-" * 50)

else:
    print("Failed")'''

#Program 5: Web Scraper - Extract Website Title

import requests
from bs4 import BeautifulSoup

url = "https://quotes.toscrape.com/"

response = requests.get(url)

if response.status_code == 200:

    soup = BeautifulSoup(response.text, "html.parser")

    print("Website Title:", soup.title.text)

else:
    print("Failed")