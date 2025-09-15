from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
import os

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///notes.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = os.urandom(24)

db = SQLAlchemy(app)

class Note(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    content = db.Column(db.Text, nullable=True)

    def __repr__(self):
        return f"<Note {self.id} {self.title}>"

@app.route('/')
def index():
    notes = Note.query.order_by(Note.id.desc()).all()
    return render_template('index.html', notes=notes)

@app.route('/create', methods=['GET', 'POST'])
def create():
    if request.method == 'POST':
        title = request.form.get('title', '').strip()
        content = request.form.get('content', '').strip()
        if not title:
            flash('Title is required.', 'danger')
            return redirect(url_for('create'))
        note = Note(title=title, content=content)
        db.session.add(note)
        db.session.commit()
        flash('Note created.', 'success')
        return redirect(url_for('index'))
    return render_template('form.html', action='Create', note=None)

@app.route('/edit/<int:note_id>', methods=['GET', 'POST'])
def edit(note_id):
    note = Note.query.get_or_404(note_id)
    if request.method == 'POST':
        title = request.form.get('title', '').strip()
        content = request.form.get('content', '').strip()
        if not title:
            flash('Title is required.', 'danger')
            return redirect(url_for('edit', note_id=note_id))
        note.title = title
        note.content = content
        db.session.commit()
        flash('Note updated.', 'success')
        return redirect(url_for('index'))
    return render_template('form.html', action='Edit', note=note)

@app.route('/delete/<int:note_id>', methods=['POST'])
def delete(note_id):
    note = Note.query.get_or_404(note_id)
    db.session.delete(note)
    db.session.commit()
    flash('Note deleted.', 'success')
    return redirect(url_for('index'))

if __name__ == '__main__':
    # ✅ Flask 3.x compatible way of creating tables
    with app.app_context():
        db.create_all()
    app.run(debug=True, port=5000)
