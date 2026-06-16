import requests
from bs4 import BeautifulSoup
import json
url="https://quotes.toscrape.com/"
response= requests.get(url)
soup=BeautifulSoup(response.text,"html.parser")


quotes= soup.find_all("span", class_ ="text")
authors= soup.find_all("small",class_="author" )

for quote, author in zip(quotes,authors):
    print(f"quotes: {quote.text}")
    print(f"authors: {author.text}")
    print("------------------------------------------")



data=[]
for quote,author in zip (quotes,authors):
    data.append({
        "quote": quote.text,
        "author": author.text
    })

with open ("quotes.json","w") as f:
    json.dump(data,f,indent=4)

print("data saved")
print(len(data))