from flask import Flask 
app = Flask(__name__)

@app.get("/")
def home():
    return{
        "Message":"Hello from flask",
        "application": "Flask application"
    }
    
if __name__ == "__main__":
    app.run(debug=True)