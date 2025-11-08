from bs4 import BeautifulSoup
import json
import requests
import time
import random
dataset = []
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/118.0.5993.90 Safari/537.36"
}
def normalize_rating(rating):
    rating = rating.upper()
    number = 0
    try:
        number = float(rating)
    except:
        if "M" in rating:
            rating = rating.replace("M","")
            try:
                number = float(rating)
                number = number*1000000
            except:
                pass
        if "K" in rating:
            rating = rating.replace("K","")
            try:
                number = float(rating)
                number = number*1000
            except:
                pass
    return int(number)
with open("movies.json","r") as f:
    movie_info = json.load(f)
for movie_data in movie_info:
    keys_to_keep = ["title","year","rating","genre"]
    smaller_set = {key:movie_data.get(key) for key in keys_to_keep} #Keys to keep in new movie data

    url = movie_data.get("imdb_link") 
    response = requests.get(url=url,headers=headers)
    text = response.text
    soup = BeautifulSoup(text,"lxml")

    director_field = soup.find("a",class_="ipc-metadata-list-item__list-content-item ipc-metadata-list-item__list-content-item--link")
    director = director_field.get_text() #Director of the movie

    voting_field = soup.find("div",class_ = "eNfgcR")
    voting_text = voting_field.get_text()
    normalized_vote = normalize_rating(voting_text) #Number of votes as an integer

    smaller_set["Director"] = director
    smaller_set["Votes"] = normalized_vote

    dataset.append(smaller_set)
    print(f"Done with {movie_data.get('rank')}")
    time.sleep(random.uniform(2,4))

with open("new_movies.json","w") as movies:
    json.dump(dataset,movies,indent=2)