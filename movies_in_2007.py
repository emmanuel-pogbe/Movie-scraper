from bs4 import BeautifulSoup
import requests
import time
url = "https://www.imdb.com/search/title/?title_type=feature&release_date=2007-01-01,2007-12-31"

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.5",
    "Accept-Encoding": "gzip, deflate, br",
    "Connection": "keep-alive",
    "Upgrade-Insecure-Requests": "1",
}

time.sleep(2)

response = requests.get(url, headers=headers)

if response.status_code == 200:
    soup = BeautifulSoup(response.text, "lxml")
    link_data = soup.find_all("a",class_="ipc-title-link-wrapper",limit=10)
    with open("movie_links.txt","w") as m:
        for li in link_data:
            link = li["href"]
            m.write(f"https://www.imdb.com/{link} ")
else:
    print(f"Failed: {response.status_code}")
    print(response.text)