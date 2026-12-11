
from flask import Flask, jsonify
from datetime import datetime

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>DevOps Mini Project</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                background: #eef2f7;
                text-align: center;
                padding: 70px 20px;
            }
            .container {
                background: white;
                max-width: 650px;
                margin: auto;
                padding: 35px;
                border-radius: 12px;
                box-shadow: 0 4px 15px #cccccc;
            }
            h1 { color: #174ea6; }
            .success { color: green; font-weight: bold; }
            .item {
                background: #f1f5fb;
                padding: 12px;
                margin: 10px;
                border-radius: 6px;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>DevOps Mini Project</h1>
            <h2>End-to-End CI/CD Pipeline</h2>
            <p class="success">Application Running Successfully!</p>
            <div class="item">Git & GitHub - Version Control</div>
            <div class="item">GitHub Actions - Automated Testing</div>
            <div class="item">Docker - Containerization</div>
            <div class="item">Deployment - Application Hosting</div>
            <div class="item">Monitoring - Health Checks</div>
            <p>Developed using Python Flask</p>
        </div>
    </body>
    </html>
    """

@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "application": "DevOps Mini Project",
        "timestamp": datetime.now().isoformat()
    }), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
