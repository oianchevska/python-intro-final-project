import matplotlib.pyplot as plt
import requests
import argparse

API_URL = "https://openlibrary.org/search.json"

params = {
    "q": "author:hemingway OR author:tolkien OR author:king",
    "limit": 300
}

def fetch_data():

    try:
        response = requests.get(API_URL, params=params, timeout=60)
        response.raise_for_status()
        return response.json()

    except requests.exceptions.RequestException as e:
        print(f"Error: could not fetch data. {e}")
        return []


def process_data(data):

    try:
        books = data["docs"]

    except (KeyError, TypeError) as e:
        print(f"Error: unexpected API response. {e}")
        return []

    clean_data = []

    for book in books:
        clean_data.append({
            "author_name": book.get("author_name") or ["Unknown"],
            "title": book.get("title", "N/A"),
            "ebook_access": book.get("ebook_access", "N/A"),
            "edition_count": book.get("edition_count", "N/A"),
            "first_publish_year": book.get("first_publish_year", "N/A")
        })

    return clean_data


def display_results(results):
    if not results:
        print("No results found.")
        return

    print(f"\n{len(results)} result(s) found:")
    print("-" * 40)

    for r in results:
        print(f"  Author: {', '.join(r.get('author_name') or ['Unknown'])}")
        print(f"  Title: {r.get('title', 'Unknown')}")
        print(f"  First Published: {r.get('first_publish_year', 'N/A')}")
        print(f"  Edition Count: {r.get('edition_count', 'N/A')}")
        print(f"  Ebook Access: {r.get('ebook_access', 'N/A')}")
        print("-" * 40)


def visualize_data(results, author):

    # Exclude books without a valid edition count
    valid_books = []

    for book in results:
        if isinstance(book["edition_count"], int):
            valid_books.append(book)

    if not valid_books:
        print("No valid data available for visualization.")
        return

    # Sort books by edition count
    sorted_data = sorted(
        valid_books,
        key=lambda x: x["edition_count"],
        reverse=True
    )

    # Select the top 10 books
    top_books = sorted_data[:10]

    labels = []
    values = []

    # Prepare data for the chart
    for book in top_books:
        labels.append(book["title"])
        values.append(book["edition_count"])

    # Create a horizontal bar chart
    plt.figure(figsize=(12, 6))
    plt.barh(labels, values)

    plt.xlabel("Edition Count")
    plt.ylabel("Book Title")
    plt.title(f"Top {len(top_books)} Books by Edition Count - {author.title()}")

    plt.gca().invert_yaxis()
    plt.tight_layout()

    # Save and display the chart
    plt.savefig("book_chart.png")
    print("Chart saved as book_chart.png")

    plt.show()


def main():

    parser = argparse.ArgumentParser(
        description="Query library data by author."
    )

    parser.add_argument("--author", type=str, required=True)
    parser.add_argument("--book", type=str, required=False)
    parser.add_argument("--chart", action="store_true")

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

    if args.book:
        result_book = []

        for book in results:
            if args.book.lower() in book["title"].lower():
                result_book.append(book)

        results = result_book

    display_results(results)
    print(f"Found {len(results)} books.")

    if args.chart:
        visualize_data(results, args.author)


if __name__ == "__main__":
    main()
