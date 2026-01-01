from fastapi import FastAPI
from pydantic import BaseModel, EmailStr
import mysql.connector
import os

app = FastAPI(title="Contact API")

# Database connection
db = mysql.connector.connect(
    host=os.getenv("DB_HOST"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASS"),
    database=os.getenv("DB_NAME")
)

# Request model (validation happens automatically)
class Contact(BaseModel):
    name: str
    email: EmailStr
    subject: str
    message: str

@app.post("/contact")
def save_contact(contact: Contact):
    cursor = db.cursor()
    query = """
        INSERT INTO contacts (name, email, subject, message)
        VALUES (%s, %s, %s, %s)
    """
    cursor.execute(query, (
        contact.name,
        contact.email,
        contact.subject,
        contact.message
    ))
    db.commit()

    return {"status": "Message saved successfully"}

