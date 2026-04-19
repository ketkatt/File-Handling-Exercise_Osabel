# Exercise 2: File Handling

try:
    note = input("Enter a short note/message: ")

    with open("notes.txt", "w") as file:
        file.write(note + "\n")

    print("\nYour note has been saved to notes.txt.\n")

    with open("notes.txt", "r") as file:
        content = file.read()
        print("Current contents of notes.txt:\n")
        print(content)
        
    new_note = input("\nEnter another note/message to add: ")

    with open("notes.txt", "a") as file:
        file.write(new_note + "\n")

    with open("notes.txt", "r") as file:
        updated_content = file.read()
        print("\nUpdated contents of notes.txt:\n")
        print(updated_content)
        
except FileNotFoundError:
    print("Error: The file notes.txt was not found!")

else:
    print("File handling operations completed successfully.")

finally:
    print("Program Completed.")