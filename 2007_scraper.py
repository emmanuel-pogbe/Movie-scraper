from bs4 import BeautifulSoup
import requests
import time
import helper_func
import random
import json
all_new_entries = []
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.5",
    "Accept-Encoding": "gzip, deflate, br",
    "Connection": "keep-alive",
    "Upgrade-Insecure-Requests": "1",
}
with open("movie_links.txt","r") as m:
    links = m.read()
    split_links = links.split()
for link in split_links:
    html = requests.get(link,headers=headers)
    html_text = html.text
    soup = BeautifulSoup(html_text,"lxml")
    body = soup.find("body")

    title = body.find("span",class_ = "hero__primary-text").get_text()
    year_area = body.find("div",class_="sc-af040695-0 iOwuHP")
    year_str = year_area.find("a",class_="ipc-link ipc-link--baseAlt ipc-link--inherit-color").get_text()
    year = int(year_str)

    rating = body.find("span",class_="sc-4dc495c1-1 lbQcRY").get_text()

    genres_raw = body.find_all("a",class_ = "ipc-chip ipc-chip--on-baseAlt")
    genre = []
    for gen_tag in genres_raw:
        gen = gen_tag.get_text()
        genre.append(gen)

    directors_raw = body.find("li", attrs= {
                "class":"ipc-metadata-list__item ipc-metadata-list__item--align-end",
                "data-testid":"title-pc-principal-credit"
    })           
    directors = directors_raw.find_all("a",class_="ipc-metadata-list-item__list-content-item ipc-metadata-list-item__list-content-item--link")
    director = ""
    if len(directors) ==1:
        director = directors[0].get_text()
    else:
        director = []
        for d in directors:
            director.append(d.get_text())

    votes_raw = body.find("div",class_ = "sc-4dc495c1-3 eNfgcR").get_text()
    votes = helper_func.normalize_rating(votes_raw)
    keys = ["title","year","rating","genre","director","votes"]
    entry_2007 = {
        "title":title,
        "year":year,
        "rating":rating,
        "genre":genre,
        "director":director,
        "votes":votes,
    }
    all_new_entries.append(entry_2007)
    print(f"Done with {title}")

    time.sleep(random.uniform(2,4))
with open("new_movies.json","r") as r:
    original_dataset = json.load(r)
for entry in all_new_entries:
    original_dataset.append(entry)
with open("current.json","w") as current:
    json.dump(original_dataset,current,indent=2)