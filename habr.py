import requests
from bs4 import BeautifulSoup

# Определяем список ключевых слов:
KEYWORDS = ['дизайн', 'фото', 'web', 'python']

url = "https://habr.com/ru/articles/"
response = requests.get(url)
response.raise_for_status()

soup = BeautifulSoup(response.text, "html.parser")
articles = soup.find_all("article")

for article in articles:
    # Заголовок
    title_tag = article.find("h2")
    if not title_tag:
        continue
    title = title_tag.text.strip()
    link = "https://habr.com" + title_tag.find("a")["href"]

    # Дата
    date_tag = article.find("time")
    date = date_tag["datetime"] if date_tag else "нет даты"

    # Превью-текст (заголовок + хабы + описание)
    preview_text = article.text.lower()

    # Проверяем ключевые слова
    if any(keyword.lower() in preview_text for keyword in KEYWORDS):
        print(f"{date} – {title} – {link}")