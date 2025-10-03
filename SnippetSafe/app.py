import os
from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy

# --- App Configuration ---
app = Flask(__name__)
# Get the base directory of the project
basedir = os.path.abspath(os.path.dirname(__file__))
# Configure the secret key for session management
app.config['SECRET_KEY'] = 'a-very-secret-key-that-you-should-change'
# Configure the SQLite database URI
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'snippets.db')
# Disable modification tracking to save resources
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize the database
db = SQLAlchemy(app)

# --- Database Model ---
class Snippet(db.Model):
    """
    Represents a code snippet in the database.
    """
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    code = db.Column(db.Text, nullable=False)
    language = db.Column(db.String(50), nullable=False)
    tags = db.Column(db.String(200), nullable=True) # Comma-separated tags

    def __repr__(self):
        return f'<Snippet {self.title}>'

# --- Routes ---

@app.route('/')
def index():
    """
    Main page: Displays all snippets and handles filtering by tag.
    """
    tag_filter = request.args.get('tag')
    if tag_filter:
        # Filter snippets where the tags column contains the tag
        snippets = Snippet.query.filter(Snippet.tags.like(f'%{tag_filter}%')).all()
    else:
        # Get all snippets if no filter is applied
        snippets = Snippet.query.all()
    return render_template('index.html', snippets=snippets, filter=tag_filter)

@app.route('/snippet/<int:id>')
def view_snippet(id):
    """
    Displays a single snippet in detail.
    """
    snippet = Snippet.query.get_or_404(id)
    return render_template('view_snippet.html', snippet=snippet)

@app.route('/add', methods=('GET', 'POST'))
def add_snippet():
    """
    Handles the creation of a new snippet.
    """
    if request.method == 'POST':
        title = request.form['title']
        code = request.form['code']
        language = request.form['language']
        tags = request.form['tags']

        # Simple validation
        if not title or not code or not language:
            flash('Title, Code, and Language are required!', 'error')
        else:
            new_snippet = Snippet(title=title, code=code, language=language, tags=tags)
            db.session.add(new_snippet)
            db.session.commit()
            flash('Snippet created successfully!', 'success')
            return redirect(url_for('index'))

    return render_template('add_snippet.html')

@app.route('/edit/<int:id>', methods=('GET', 'POST'))
def edit_snippet(id):
    """
    Handles editing an existing snippet.
    """
    snippet = Snippet.query.get_or_404(id)

    if request.method == 'POST':
        snippet.title = request.form['title']
        snippet.code = request.form['code']
        snippet.language = request.form['language']
        snippet.tags = request.form['tags']

        if not snippet.title or not snippet.code or not snippet.language:
            flash('Title, Code, and Language are required!', 'error')
        else:
            db.session.commit()
            flash('Snippet updated successfully!', 'success')
            return redirect(url_for('index'))

    return render_template('edit_snippet.html', snippet=snippet)

@app.route('/delete/<int:id>', methods=('POST',))
def delete_snippet(id):
    """
    Handles the deletion of a snippet.
    """
    snippet = Snippet.query.get_or_404(id)
    db.session.delete(snippet)
    db.session.commit()
    flash('Snippet deleted successfully!', 'success')
    return redirect(url_for('index'))

# --- Main Execution ---
if __name__ == '__main__':
    # Create the database tables if they don't exist
    with app.app_context():
        db.create_all()
    app.run(debug=True)