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

## Option A - Visualization
I chose the Visualization extension track to explore and present book data using Matplotlib. This extension helps users better understand the retrieved data through a visual representation.

The project uses Matplotlib to create a bar chart that displays the top 10 books for choosen author, ranked by the number of editions in the retrieved dataset.
Main Takeaway: The chart reveals which books by the selected author have been published in the largest number of editions. It also highlights the differences in edition counts between the author's most frequently published books, providing insight into their publishing history.
Why I Chose a Bar Chart: I chose a bar chart because it is a simple and effective way to compare numerical values across different categories. It makes the differences between authors easy to understand without reviewing individual book records.

## Video Demo

The video demonstrates how the application works, including API data retrieval, data processing, CLI interactions, error handling, and data visualization.

[https://youtu.be/yCSImvdSLpg](YOUR_VIDEO_LINK)