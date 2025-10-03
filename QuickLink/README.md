# QuickLink 🔗

QuickLink is a fast and simple URL shortening service built with Flask. It allows users to convert long, cumbersome URLs into short, manageable links that are easy to share.

## Features

- **Shorten URLs:** Paste any long URL to generate a unique, 6-character short link.
- **Instant Redirects:** Links are processed and redirected immediately.
- **Duplicate Prevention:** If a URL has already been shortened, the service returns the existing short link.
- **Clean UI:** A minimalist interface for a straightforward user experience.
- **Custom 404 Page:** A user-friendly error page for non-existent links.

## Technology Stack

- **Backend:** Python (Flask)
- **Database:** SQLite (with Flask-SQLAlchemy)
- **Frontend:** HTML, CSS, a touch of JavaScript for the 'Copy' button.

## Setup and Installation

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/your-username/QuickLink.git](https://github.com/your-username/QuickLink.git)
    cd QuickLink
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

5.  Open your web browser and navigate to `http://127.0.0.1:5000`. The application will create the `urls.db` database file automatically on the first run.

## How to Use

- Paste a long URL into the input field on the homepage and click "Shorten".
- The application will display the newly generated short link.
- Use the "Copy" button to easily copy the link to your clipboard.
- Accessing the short link in your browser will automatically redirect you to the original long URL.