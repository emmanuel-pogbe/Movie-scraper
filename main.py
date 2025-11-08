from bs4 import BeautifulSoup
import json
import requests
# requests.get("")
# requests.get()
# soup = BeautifulSoup()
with open("movies.json","r") as f:
    movie_info = json.load(f)
print("Top 10 movies")
for i in range(10):
    name = movie_info[i].get("title")
    print(name)
