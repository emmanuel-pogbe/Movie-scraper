from bs4 import BeautifulSoup
import json
import requests
url = "https://rexclarkeadventures.com/urhobo-tribe-in-delta-state/"
response = requests.get(url=url)
text = response.text
soup = BeautifulSoup(text,"lxml")
print(soup.prettify())