from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "<h1>🚀 Hello from AWS ECS!</h1><p>App is running on Fargate</p>"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=80)
