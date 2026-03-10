from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel
import sqlite3
from datetime import datetime

# 1. Initialize the API
app = FastAPI(title="NGO Fund Tracker API")

# 2. Define what data we expect from the user
class Donation(BaseModel):
    donor_name: str
    amount: float
    cause: str

# 3. Setup the Database
def init_db():
    conn = sqlite3.connect('ngo_funds.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS donations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            donor_name TEXT,
            amount REAL,
            cause TEXT,
            date TEXT
        )
    ''')
    conn.commit()
    conn.close()

init_db()

# 4. SERVE THE FRONTEND HOMEPAGE (This fixes the "Not Found" error)
@app.get("/")
def serve_homepage():
    return FileResponse("index.html")

# 5. Create the "Add Donation" feature
@app.post("/donations/")
def add_donation(donation: Donation):
    conn = sqlite3.connect('ngo_funds.db')
    cursor = conn.cursor()
    date_now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    cursor.execute(
        "INSERT INTO donations (donor_name, amount, cause, date) VALUES (?, ?, ?, ?)",
        (donation.donor_name, donation.amount, donation.cause, date_now)
    )
    conn.commit()
    conn.close()
    return {"message": "Donation saved successfully!"}

# 6. Create the "View Donations" feature
@app.get("/donations/")
def get_donations():
    conn = sqlite3.connect('ngo_funds.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM donations")
    rows = cursor.fetchall()
    conn.close()
    return rows