from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return """
    <h1>Hi, Saya Khaliq</h1>
    <p>Azure Cloud Learner | Python Developer</p>
    <a href="https://github.com/mbinabdulkhalim22-lgtm">GitHub Saya</a>
    """

if __name__ == '__main__':
    app.run()