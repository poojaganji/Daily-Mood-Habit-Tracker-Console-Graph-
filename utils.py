import csv
import os

def validate_mood(mood_str):
    """Check if mood is an integer between 1 and 5."""
    try:
        mood = int(mood_str)
        return 1 <= mood <= 5
    except ValueError:
        return False

def print_entries(csv_file):
    """Print all CSV entries in a table format."""
    print("\nDate       Mood Exercise Reading Meditation Notes")
    print("-" * 70)
    try:
        with open(csv_file, "r") as file:
            reader = csv.reader(file)
            
            next(reader, None)
            for row in reader:
                if row:
                    date, mood, exercise, reading, meditation, notes = row
                    print(f"{date} {mood:>5} {exercise:>8} {reading:>7} {meditation:>10} {notes}")
    except FileNotFoundError:
        print("No entries found. Add some data!")

def initialize_csv(csv_file):
    
    if not os.path.exists(csv_file):
        with open(csv_file, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Mood", "Exercise", "Reading", "Meditation", "Notes"])

