from sqlite3 import Row
import requests
from bs4 import BeautifulSoup
import csv
from datetime import datetime, timedelta
import time
import matplotlib.pyplot as plt

def scrape_detik(start_date, end_date, keyword,page):
    articles = []
    a = 1
    current_date = start_date
    with open(f'{keyword}.csv', 'w', encoding='utf-8') as file:
           for page in range(hal):
                formatted_date = current_date.strftime("%Y-%m-%d")
                url = f'https://www.detik.com/search/searchall?query={keyword}&sortby=time&fromdatex={starter_date}&todatex={endless_date}&page={page+1}'
                print(f'Fetching data from: {url}')
                response = requests.get(url)
                print(f'Response status code: {response.status_code}')
                if response.status_code == 200:
                   soup = BeautifulSoup(response.content, 'html.parser')
                   articles_div = soup.find('div', class_='list media_rows list-berita')
                   articles_list = articles_div.find_all('article')
                   for article in articles_list:
                       link = article.find('a')['href']
                       date = article.find('a').find('span', class_='date').text.replace('WIB', '').replace('detiknews', '').split(',')[1]
                       headline = article.find('a').find('h2').text
                       article_response = requests.get(link)
                       article_soup = BeautifulSoup(article_response.content, 'html.parser')
                       content_divs = article_soup.find_all('div', class_='detail__body-text itp_bodycontent')
                       for content_div in content_divs:
                           paragraphs = content_div.find_all('p')
                           print(f'done[{a}] > {headline[0:1000]}')
                           a += 1
                           wr = csv.writer(file, delimiter=',')
                           wr.writerow([headline, date, link])  
           time.sleep(1)
           current_date += timedelta(days=1)
    return articles
# Penggunaan
starter_date = "1/12/2022" # Ganti dengan tanggal awal yang diinginkan
endless_date = "31/12/2022" # Ganti dengan tanggal awal yang diinginkan
start_date = datetime(2022, 12, 1)  
end_date = datetime(2022, 12, 31)  
keyword = 'presiden'
hal=5
articles = scrape_detik(start_date, end_date, keyword,hal)
print(articles)