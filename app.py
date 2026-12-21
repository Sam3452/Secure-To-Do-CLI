import csv
import requests
import bcrypt

API_URL = "http://127.0.0.1:8000"
x = 1

print ("**********Super secret To-Do**********")

currentID = int(input("Enter is your userID"))
currentPassword = (input("Enter your password"))


file = open("users.csv", "r")
users = csv.DictReader(file)

for user in users:

    if int(user["userID"]) == currentID:
        if bcrypt.checkpw(
            currentPassword.encode('utf-8'),
            user["password"].encode('utf-8')
        ):
            print("Logged in")
            while x == 1:

                print("1) Read notes")
                print("2) Create new note")
                print("3) Delete note")

                choice = int(input("What do you want to do"))
                if choice == 1:
                    response = requests.get(f"{API_URL}/notes", params={"userID": currentID})
                    print("Your notes")
                    notes = response.json()

                    for note in notes:
                        print("-------------------------")
                        print("NoteID :", note["noteID"])
                        print("Content :", note["content"])
                        print("-------------------------")

                elif choice == 2:
    
                    currentNoteContent = input("Note contents: ")

                    newNote = {
                        "userID": currentID,
                        "content": currentNoteContent
                    }

                    response = requests.post(
                        f"{API_URL}/create_note",
                        json=newNote
                    )
                    
                    print("Processing request...")
                    print(response.json())
                    
                    
                elif choice == 3:
                    noteNum = int(input("What note would you like to delete?"))

                    response = requests.delete(
                        f"{API_URL}/delete_note", params = {"noteID": noteNum}
                    )
                
                    print(response.json())

        else:
            print("Not recognised")
        break
    else:
        print("User not found")
        
        




