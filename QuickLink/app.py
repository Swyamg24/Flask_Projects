import os
import string
import random
from flask import Flask, render_template, request, redirect, flash
from flask_sqlalchemy import SQLAlchemy

# --- App Configuration ---
app = Flask(__name__)
# Get the base directory of the project
basedir = os.path.abspath(os.path.dirname(__file__))
# Configure the secret key for session management
app.config['SECRET_KEY'] = 'another-secret-key-you-must-change'
# Configure the SQLite database URI
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'urls.db')
# Disable modification tracking to save resources
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize the database
db = SQLAlchemy(app)

# --- Database Model ---
class URLMap(db.Model):
    """
    Represents a mapping between a long URL and its short code.
    """
    id = db.Column(db.Integer, primary_key=True)
    long_url = db.Column(db.String(500), nullable=False)
    short_code = db.Column(db.String(6), unique=True, nullable=False)

    def __repr__(self):
        return f'<URLMap {self.short_code}>'

# --- Helper Function ---
def generate_short_code():
    """
    Generates a unique 6-character short code.
    """
    characters = string.ascii_letters + string.digits
    while True:
        # Generate a random 6-character string
        short_code = ''.join(random.choices(characters, k=6))
        # Check if the code already exists in the database
        if not URLMap.query.filter_by(short_code=short_code).first():
            return short_code

# --- Routes ---

@app.route('/', methods=['GET', 'POST'])
def index():
    """
    Main page: Handles URL shortening form submission.
    """
    if request.method == 'POST':
        long_url = request.form['long_url']
        
        # Simple validation
        if not long_url:
            flash('Please enter a URL!', 'error')
            return redirect('/')

        # Check if the URL has already been shortened
        existing_url = URLMap.query.filter_by(long_url=long_url).first()
        if existing_url:
            short_url = request.host_url + existing_url.short_code
            return render_template('index.html', short_url=short_url)

        # If not, create a new short URL
        short_code = generate_short_code()
        new_url_map = URLMap(long_url=long_url, short_code=short_code)
        db.session.add(new_url_map)
        db.session.commit()
        
        short_url = request.host_url + short_code
        return render_template('index.html', short_url=short_url)

    return render_template('index.html')

@app.route('/<short_code>')
def redirect_to_url(short_code):
    """
    Redirects a short URL to its corresponding long URL.
    """
    url_map = URLMap.query.filter_by(short_code=short_code).first()
    if url_map:
        return redirect(url_map.long_url)
    else:
        # If the short code is not found, render a 404 page
        return render_template('not_found.html'), 404

# --- Main Execution ---
if __name__ == '__main__':
    # Create the database tables if they don't exist
    with app.app_context():
        db.create_all()
    app.run(debug=True)