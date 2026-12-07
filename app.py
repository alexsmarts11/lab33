from flask import Flask
import time

app = Flask(__name__)

@app.route('/')
def home():
    return "<h1>Статическая страница (должна кэшироваться)</h1>"

@app.route('/api/time')
def dynamic_time():
    time.sleep(1)
    return {"current_time": "2026-12-07", "data": "Это динамический ответ с задержкой"}