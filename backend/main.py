from fastapi import FastAPI
from pydantic import BaseModel, EmailStr
import mysql.connector
import os

app = FastAPI()

class Contact(BaseModel):
    name: str
    email: EmailStr
    subject: str
    message: str

@app.post("/contact")
def save_contact(contact: Contact):
    conn = mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASS"),
        database=os.getenv("DB_NAME"),
        autocommit=True   # 🔑 THIS FIXES IT
    )

    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO contacts (name, email, subject, message) VALUES (%s, %s, %s, %s)",
        (contact.name, contact.email, contact.subject, contact.message)
    )

    cursor.close()
    conn.close()

    return {"status": "Message stored successfully"}

