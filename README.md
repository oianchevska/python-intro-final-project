# [Open Library Book Explorer]

A Python command-line application that retrieves and processes book data from the Open Library API. 
It allows users to search for books by author and displays information
such as the book title, author, first publication year, number of editions, and ebook availability.

## API

This project uses the [API_URL](https://openlibrary.org/search.json) API.

## Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/oianchevska/python-intro-final-project
   cd python-intro-final-project
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   source .venv/bin/activate      # macOS/Linux
   # .venv\Scripts\activate       # Windows
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

```bash
python main.py
```
Run the program by providing an author's name as a command-line argument:

python main.py --author Hemingway

The program retrieves book data from the Open Library API, processes the data, and filters the results based on the author's name provided by the user.

The search is case-insensitive and supports partial name matches within the retrieved dataset.

The results are displayed in the terminal and include:

Author name
Book title
First publication year
Number of editions
Ebook availability

Search Examples

python main.py --author Hemingway
python main.py --author Tolkien
python main.py --author "Stephen King"


## CLI Interactions

Describe each interaction your CLI supports. For example:

- **Filter by author** — provide a full or partial author name using the --author argument to display all matching books from the retrieved dataset

- **Filter by book** — provide a full or partial book name using the --book argument to display all matching books from the retrieved dataset

