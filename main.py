from datetime import datetime
import os
import csv
from utils import validate_mood, print_entries, initialize_csv

CSV_FILE = "mood_tracker.csv"

def get_yes_no(prompt):
    while True:
        val = input(prompt).strip().lower()
        if val in ["yes", "no"]:
            return val
        print("Please type 'yes' or 'no' only.")

def add_entry():
    date = datetime.now().strftime("%Y-%m-%d")
    while True:
        mood = input("Mood (1-5): ")
        if validate_mood(mood):
            break
        print("Invalid mood. Enter a number from 1 to 5.")
    exercise = get_yes_no("Did you exercise? (yes/no): ")
    reading = get_yes_no("Did you read? (yes/no): ")
    meditation = get_yes_no("Did you meditate? (yes/no): ")
    notes = input("Any notes?: ").strip()
    with open(CSV_FILE, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, mood, exercise, reading, meditation, notes])
    print("Entry saved!")

def main():
    initialize_csv(CSV_FILE)
    while True:
        print("\nMood & Habit Tracker")
        print("1. Add Entry")
        print("2. View All Entries")
        print("3. Visualize Data")
        print("4. Exit")
        choice = input("Choose an option: ")
        if choice == '1':
            add_entry()
        elif choice == '2':
            print_entries(CSV_FILE)
        elif choice == '3':
            from report import plot_mood_trend, plot_habit_consistency
            plot_mood_trend(CSV_FILE)
            plot_habit_consistency(CSV_FILE)
        elif choice == '4':
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()




