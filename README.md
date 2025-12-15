# 本地示例登录网站

这是一个演示用的小网站，包含注册、登录、会话管理。后端基于 Flask，用户密码以明文保存到 `users.txt`（仅用于演示，请勿用于生产）。

运行：

```bash
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

打开浏览器访问 `http://127.0.0.1:5000`。

示例用户：`test` / `password`。
