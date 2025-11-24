import requests
from bs4 import BeautifulSoup
import os

url = "https://www.zomato.com/"
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

print("Sending request to:", url)
resp = requests.get(url, headers=headers)
print("Response code:", resp.status_code)

bs = BeautifulSoup(resp.text, "html.parser")
formatted_text = bs.prettify()

filename = "scrapping.html"
with open(filename, "w", encoding="utf-8") as f:
    f.write(formatted_text)

print("File created at:", os.path.abspath(filename))
print("Number of <img> tags:", len(bs.find_all("img")))
print("Number of <a> tags:", len(bs.find_all("a")))
