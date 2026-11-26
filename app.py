from flask import Flask
import os
import socket

app = Flask(__name__)

@app.route('/')
def hello():
    html = "<h3>Welcome to Cloud Computing 101!</h3>"            "<b>Hostname:</b> {hostname}<br/>"            "<b>Environment:</b> {env}"
    return html.format(hostname=socket.gethostname(), env=os.getenv("ENV", "Development"))

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=80)