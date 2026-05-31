import os
from datetime import datetime

DIARY_FILE = "my_diary.txt"

def write_entry():
    """Appends a new dated entry to the diary file."""
    print("\n--- Write New Entry ---")
    print("Type your thoughts below. Press Enter on an empty line to finish:")
    
    lines = []
    while True:
        line = input("> ")
        if line == "":
            break
        lines.append(line)
        
    if not lines:
        print("Entry was empty. Nothing saved.")
        return
    # Format the entry with a timestamp
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    entry_text = f"\n{'='*40}\nDate: {timestamp}\n{'='*40}\n"
    entry_text += "\n".join(lines) + "\n"

    try:
        with open(DIARY_FILE, "a", encoding="utf-8") as file:
            file.write(entry_text)
        print("Your entry has been saved successfully!")
        
    except PermissionError:
        print("Error: You do not have permission to write to this file.")
    except Exception as e:
        print(f"An unexpected error occurred while saving: {e}")

def view_entries():
    """Reads and displays all past diary entries."""
    print("\n--- Past Diary Entries ---")
    
    try:
        with open(DIARY_FILE, "r", encoding="utf-8") as file:
            content = file.read().strip()
        if not content:
            print("Your diary is currently empty.")
        else:
            print(content)
            
    except FileNotFoundError:
        print("No diary file found yet. Try writing your first entry!")
    except PermissionError:
        print("Error: You do not have permission to read this file.")
    except Exception as e:
        print(f"An unexpected error occurred while reading: {e}")

def main():
    """Main application loop."""
    print("Welcome to your Personal Diary Application!")
    
    while True:
        print("\nMain Menu:")
        print("1. Write a new entry")
        print("2. View past entries")
        print("3. Exit")
        
        choice = input("Choose an option (1-3): ").strip()
        if choice == "1":
            write_entry()
        elif choice == "2":
            view_entries()
        elif choice == "3":
            print("Goodbye! Keep writing.")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")

if __name__ == "__main__":
    main()    