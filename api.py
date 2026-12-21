from fastapi import FastAPI
from pydantic import BaseModel
import os
import csv

CSV_FILE = "notes.csv"

app = FastAPI()

class Note(BaseModel):
    userID: int
    content: str

if not os.path.exists(CSV_FILE):
    with open(CSV_FILE, 'w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(["userID", "noteID", "content"])

@app.get("/")
def home():
    return {"message": "API is online"}

@app.get("/notes")
def allNotes(userID: int):
    with open (CSV_FILE, "r", newline='') as file:
        reader = csv.DictReader(file)

        user_notes = [
            note for note in reader
            if int(note["userID"]) == userID
        ]

        return user_notes

@app.post("/create_note")
def create_note(note: Note):

    with open("notes.csv", "r") as file:
        notes = list(csv.DictReader(file))

    if notes:
        newID = max(int(n["noteID"]) for n in notes) + 1
    else:
        newID = 1
    with open(CSV_FILE, 'a', newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["userID", "noteID", "content"]
        )

        writer.writerow({
            "userID": note.userID,
            "noteID": newID,
            "content": note.content
        })

    return {
        "message": "Note has been created",
        "note": note
    }

@app.delete("/delete_note")
def delete_note(noteID: int):

    with open("notes.csv", 'r') as file:
        notes = list(csv.DictReader(file))

    notes = [note for note in notes if int(note["noteID"]) != noteID]

    with open(CSV_FILE, 'w', newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["userID", "noteID", "content"])
        writer.writeheader()
        writer.writerows(notes)

    return {"message": "Note deleted"}



