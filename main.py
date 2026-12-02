import requests
import argparse

API_URL = "https://openlibrary.org/search.json"
params = {
    "q": "author:hemingway OR author:tolkien OR author:king",
    "limit": 300}

def fetch_data():
  
    try:
        response = requests.get(API_URL, params=params)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error: could not fetch data. {e}")
        return []


def process_data(data):
      #"""Extract and transform the fields you need. Returns a list of dictionaries."""
    books = data["docs"]
    clean_data = []
    for book in books:
        clean_data.append ({"author_name":book.get("author_name","N/A"),
                    "title":book.get("title","N/A"),
                    "ebook_access": book.get("ebook_access","N/A"), 
                    "edition_count":book.get("edition_count","N/A"),
                    "first_publish_year": book.get("first_publish_year", "N/A")})

    return clean_data


def display_results(results):
    #"""Print results to the terminal in a readable format."""
    if not results:
        print("No results found.")
        return
     
    print(f"\n{len(results)} result(s) found:")
    print("-" * 40)

    for r in results:
        #print(r["author_name"])
        print(f"  Author:     {', '.join(r.get('author_name') or ['Unknown'])}")
        print(f"  Title:     {r.get('title', 'Unknown')}")
        print(f"  First Published: {r.get('first_publish_year', "N/A")}")
        print(f"  Edition Count: {r.get('edition_count', "N/A"):,}")
        print("-" * 40)




def main():
    parser = argparse.ArgumentParser(description="Query library data by author.")
    parser.add_argument("--author", type=str, required=True)
    args = parser.parse_args()

    data = fetch_data()

    if not data:
        return

    records = process_data(data)

    results = []

    for book in records:
        for author in book["author_name"]:
            if args.author.lower() in author.lower():
                results.append(book)
                break

    print(f"Found {len(results)} books.")
    display_results(results)


    print(f"Found {len(results)} books.")


    #print(f"Fetched {len(records)} records.")
    #print(records[0])  # inspect the first record
    #print(records)
    #display_results(records)


if __name__ == "__main__":
    main()
