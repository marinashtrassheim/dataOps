from flask import Flask
import os

app = Flask(__name__)
version = os.environ.get('APP_VERSION', 'v1.0')

@app.route('/')
def hello_world():
    return 'Hello, World!'

@app.route('/version')
def show_version():
    return f'App version: {version}'

@app.route('/health')
def health():
    return 'OK', 200

if __name__ == "__main__":
    app.run(debug=False, host='0.0.0.0', port=8000)