from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "Hello, Flask API!"

@app.route('/status')
def status():
    return {"status": "API is running"}

@app.route('/contact')
def contact():
    return {"contact": "sachin verma"}

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)