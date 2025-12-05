import csv, requests, time
from bs4 import BeautifulSoup

CSV_FILE = "Datasets/quotes.csv"
URL_SITE = "https://quotes.toscrape.com/page/"
page = 1

with open(CSV_FILE, 'w', newline='') as csv_file:
    fields_name = ['quote', 'author', 'tags']
    writer = csv.DictWriter(csv_file, fieldnames=fields_name)
    writer.writeheader()

    while True:
        url = URL_SITE + str(page) + '/'
        try:
            response = requests.get(url)
            response.raise_for_status()
        except requests.RequestException as e:
            print(f"Failed: {e}")
            break

        soup = BeautifulSoup(response.content, 'html.parser')

        quotes = soup.find_all('div', class_='quote')

        if not quotes:
            break

        for quote in quotes:
            text = quote.find('span', class_='text')
            if text is not None:
                text = text.get_text()
            
            author = quote.find('small', class_='author')
            if author is not None:
                author = author.get_text()

            tags = quote.find_all('a', class_='tag')
            tag_list = []

            for tag in tags:
                tag_list.append(tag.get_text())
                
            writer.writerow({'quote': text, 'author': author, 'tags': ','.join(tag_list)})
        
        page +=1
        time.sleep(1)

