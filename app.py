from flask import Flask, render_template, request, redirect
import mysql.connector
import os

app = Flask(__name__)

# MySQL connection using environment variables (replace with your RDS info)
db = mysql.connector.connect(
    host=os.getenv("DB_HOST", "YOUR_RDS_ENDPOINT"),
    user=os.getenv("DB_USER", "YOUR_DB_USER"),
    password=os.getenv("DB_PASSWORD", "YOUR_DB_PASSWORD"),
    database=os.getenv("DB_NAME", "blog_db")
)
cursor = db.cursor(dictionary=True)

# Home page
@app.route('/')
def home():
    cursor.execute("SELECT * FROM posts")
    posts = cursor.fetchall()
    return render_template('index.html', posts=posts)

# Add new post
@app.route('/add', methods=['POST'])
def add_post():
    title = request.form['title']
    content = request.form['content']
    cursor.execute("INSERT INTO posts (title, content) VALUES (%s, %s)", (title, content))
    db.commit()
    return redirect('/')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
