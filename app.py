from flask import Flask, render_template, request, redirect, url_for, session, flash
import os

USERS_FILE = 'users.txt'

app = Flask(__name__)
app.secret_key = os.environ.get('FLASK_SECRET', 'dev-secret')


def read_users():
    users = {}
    if os.path.exists(USERS_FILE):
        with open(USERS_FILE, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                if ':' in line:
                    username, pwd = line.split(':', 1)
                    users[username] = pwd
    return users


def save_user(username, password):
    with open(USERS_FILE, 'a', encoding='utf-8') as f:
        f.write(f"{username}:{password}\n")


@app.route('/')
def index():
    if session.get('username'):
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '')
        users = read_users()
        if username in users and users[username] == password:
            session['username'] = username
            flash('登录成功', 'success')
            return redirect(url_for('dashboard'))
        flash('用户名或密码错误', 'danger')
    return render_template('login.html')


@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '')
        if not username or not password:
            flash('用户名和密码不能为空', 'warning')
            return render_template('register.html')
        users = read_users()
        if username in users:
            flash('用户名已存在', 'warning')
            return render_template('register.html')
        save_user(username, password)
        flash('注册成功，请登录', 'success')
        return redirect(url_for('login'))
    return render_template('register.html')


@app.route('/dashboard')
def dashboard():
    username = session.get('username')
    if not username:
        flash('请先登录', 'warning')
        return redirect(url_for('login'))
    return render_template('dashboard.html', username=username)


@app.route('/logout')
def logout():
    session.pop('username', None)
    flash('已登出', 'info')
    return redirect(url_for('login'))


if __name__ == '__main__':
    app.run(debug=True)
