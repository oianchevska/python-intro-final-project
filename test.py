import requests

import argparse

url = "https://openlibrary.org/search.json" 
params = {
    "q": "author:hemingway OR author:tolkien OR author:king",
    "limit": 300}
response = requests.get(url, params=params)

print("Status code:", response.status_code)
data = response.json()
clean_data = data["docs"]
#print(clean_data)

result = []
for book in clean_data:
    result.append ({"author_name":book.get("author_name","N/A"),
                    "title":book.get("title","N/A"),
                    "ebook_access": book.get("ebook_access","N/A"), 
                    "edition_count":book.get("edition_count","N/A"),
                    "first_publish_year": book.get("first_publish_year", "N/A")})



parser = argparse.ArgumentParser()

parser.add_argument("--author", type=str, required=True)

args = parser.parse_args()

print(args.author)