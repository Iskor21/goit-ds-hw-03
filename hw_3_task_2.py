import requests
from bs4 import BeautifulSoup
import json

BASE_URL = "http://quotes.toscrape.com"

def scrape_quotes():
    quotes = []
    authors = {}

    url = BASE_URL
    while url:
        response = requests.get(url)
        if response.status_code != 200:
            print(f"Помилка доступу до {url}")
            break

        soup = BeautifulSoup(response.text, "html.parser")

        # Збираємо цитати
        for quote in soup.select(".quote"):
            text = quote.select_one(".text").get_text(strip=True)
            author = quote.select_one(".author").get_text(strip=True)
            tags = [tag.get_text(strip=True) for tag in quote.select(".tags .tag")]

            quotes.append({
                "text": text,
                "author": author,
                "tags": tags
            })

            # Збираємо інформацію про автора
            author_link = quote.select_one("span a")["href"]
            author_url = BASE_URL + author_link
            if author not in authors:
                author_page = requests.get(author_url)
                author_soup = BeautifulSoup(author_page.text, "html.parser")
                born_date = author_soup.select_one(".author-born-date").get_text(strip=True)
                born_location = author_soup.select_one(".author-born-location").get_text(strip=True)
                description = author_soup.select_one(".author-description").get_text(strip=True)

                authors[author] = {
                    "name": author,
                    "born_date": born_date,
                    "born_location": born_location,
                    "description": description
                }

        # Переходимо на наступну сторінку
        next_btn = soup.select_one(".next a")
        if next_btn:
            url = BASE_URL + next_btn["href"]
        else:
            url = None

    # Запис у файли
    with open("quotes.json", "w", encoding="utf-8") as f:
        json.dump(quotes, f, ensure_ascii=False, indent=4)

    with open("authors.json", "w", encoding="utf-8") as f:
        json.dump(list(authors.values()), f, ensure_ascii=False, indent=4)

    print("✅ Дані збережено у quotes.json та authors.json")

if __name__ == "__main__":
    scrape_quotes()
