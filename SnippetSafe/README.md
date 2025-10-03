# SnippetSafe 📝

SnippetSafe is a simple and efficient web application built with Flask to help developers save, organize, and manage their personal code snippets.

## Features

- **Create, Read, Update, Delete (CRUD):** Full functionality to manage your code snippets.
- **Language Specification:** Clearly label what language each snippet is written in.
- **Tagging System:** Add comma-separated tags to snippets for easy categorization.
- **Filter by Tag:** Quickly find the snippets you need by filtering the main view by any tag.
- **Clean UI:** A minimalist and responsive user interface for a seamless experience.

## Technology Stack

- **Backend:** Python (Flask)
- **Database:** SQLite (with Flask-SQLAlchemy)
- **Frontend:** HTML, CSS

## Setup and Installation

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/Swyamg24/SnippetSafe.git](https://github.com/Swyamg24/SnippetSafe.git)
    cd SnippetSafe
    ```

2.  **Create and activate a virtual environment:**
    ```bash
    # For Windows
    python -m venv venv
    venv\Scripts\activate

    # For macOS/Linux
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Install the dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Run the application:**
    ```bash
    python app.py
    ```

5.  Open your web browser and navigate to `http://127.0.0.1:5000`. The application will create the `snippets.db` file automatically on the first run.

## How to Use

- Visit the homepage to see all your snippets.
- Use the "Filter by tag" input to search for snippets with a specific tag.
- Click "Add New Snippet" to go to a form where you can add a title, language, tags, and the code itself.
- Click "View" on any snippet to see its full content.
- On the view page, you can choose to "Edit" or "Delete" the snippet.