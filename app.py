from flask import Flask, render_template, redirect, url_for
import sqlite3

app = Flask(__name__)

def get_db():
    conn = sqlite3.connect('coffee.db')
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    conn.execute('''CREATE TABLE IF NOT EXISTS coffees
                    (id INTEGER PRIMARY KEY, name TEXT, origin TEXT, votes INTEGER)''')
    count = conn.execute('SELECT COUNT(*) FROM coffees').fetchone()[0]
    if count == 0:
        coffees = [
            ('Ethiopian Yirgacheffe', 'Ethiopia', 0),
            ('Sumatra Mandheling', 'Indonesia', 0),
            ('Colombian Huila', 'Colombia', 0),
            ('Kenyan AA', 'Kenya', 0),
            ('Guatemala Antigua', 'Guatemala', 0),
            ('Mexican Chiapas', 'Mexico', 0),
            ('Cold Brew', 'Cold Brew', 0),
            ('Vanilla Latte', 'Espresso + Milk', 0),
        ]
        conn.executemany('INSERT INTO coffees (name, origin, votes) VALUES (?,?,?)', coffees)
    conn.commit()
    conn.close()

@app.route('/')
def index():
    conn = get_db()
    coffees = conn.execute('SELECT * FROM coffees ORDER BY votes DESC').fetchall()
    conn.close()
    return render_template('index.html', coffees=coffees)

@app.route('/vote/<int:coffee_id>')
def vote(coffee_id):
    conn = get_db()
    conn.execute('UPDATE coffees SET votes = votes + 1 WHERE id = ?', (coffee_id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

if __name__ == '__main__':
    init_db()
    app.run(debug=True)