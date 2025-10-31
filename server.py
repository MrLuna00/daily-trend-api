# server.py
from flask import Flask
import subprocess

app = Flask(__name__)

@app.route('/')
def home():
    # Run your trend tracker
    result = subprocess.check_output(['python', 'app.py'], text=True)
    return f"<pre>{result}</pre>"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
