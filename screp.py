
import requests
from bs4 import BeautifulSoup

# Step 1: Define the website URL
url = "https://foodmandu.com/"

# Step 2: Send a GET request to fetch the webpage
response = requests.get(url)

# Step 3: Parse the HTML content using BeautifulSoup
soup = BeautifulSoup(response.text, 'html.parser')

# Step 4: Find all <h2> tags and print their text
print("All <h2> Headings Found:\n")
for title in soup.find_all('h2'):
    print("-", title.text.strip())

# Step 5: Count the number of <img> tags (images)
images = soup.find_all('img')
print("\nTotal number of <img> tags (images):", len(images))

# Step 6: Count the number of <a> tags (hyperlinks)
anchors = soup.find_all('a')
print("Total number of <a> tags (links):", len(anchors))
