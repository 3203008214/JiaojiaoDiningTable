from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = 'your_secret_key'  # 用于会话和闪存的密钥，确保安全性和唯一性

users = {
    'admin': 'password123'  # 示例用户和密码，实际应用中应从数据库加载用户信息
}


@app.route('/')
def home():
    return render_template('login.html')


@app.route('/login', methods=['POST'])
def login():
    username = request.form['username']
    password = request.form['password']

    if username in users and users[username] == password:
        return redirect(url_for('success'))  # 重定向到成功页面（需要创建）或主页等。
    else:
        flash('Invalid username or password')  # 使用闪存消息提示错误信息。
        return redirect(url_for('home'))  # 返回到登录页面。


@app.route('/success')
def success():
    return 'Login successful!'  # 成功后的响应或重定向到主页等。


if __name__ == '__main__':
    app.run(debug=True)  # 运行Flask应用，debug模式便于开发。生产环境应关闭debug模式。