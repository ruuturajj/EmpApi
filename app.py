from flask import Flask 
app = Flask(__name__)


employees=[
    {
        "id": 1,
        "name": "John Doe",
        "city": "New York",
        "department": "Engineering"
    },
    {
        "id": 2,
        "name": "Jane Smith",
        "city": "Los Angeles",
        "department": "Marketing"
    },
    {
        "id": 3,
        "name": "Michael Johnson",
        "city": "Chicago",
        "department": "Sales"
    }
]

@app.get('/employees')
def get_employees():
    return employees, 200
    

@app.get("/")
def home():
    return{
        "Message":"Hello from flask",
        "application": "Flask application"
    }
    
if __name__ == "__main__":
    app.run(debug=True)