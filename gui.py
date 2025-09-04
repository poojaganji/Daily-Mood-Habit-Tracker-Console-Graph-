import tkinter as tk
from tkinter import ttk, messagebox, Toplevel, Text, Scrollbar, RIGHT, LEFT, Y, BOTH, END
from datetime import datetime
from plyer import notification
import csv
from report import plot_mood_trend, plot_habit_consistency
from utils import initialize_csv, validate_mood

CSV_FILE = "mood_tracker.csv"

class MoodHabitTrackerApp:

    def __init__(self, root):
        self.root = root
        self.root.title("Daily Mood & Habit Tracker")
        self.root.geometry("520x470")
        self.root.configure(bg="#f0f4f8")

        initialize_csv(CSV_FILE)

        self.send_reminder()

        style = ttk.Style()
        style.configure("TLabel", font=("Segoe UI", 11), background="#f0f4f8")
        style.configure("TButton", font=("Segoe UI", 11), padding=6)

        main_frame = ttk.Frame(root, padding="20 20 20 20")
        main_frame.pack(fill=tk.BOTH, expand=True)

        title_label = ttk.Label(main_frame, text="Daily Mood & Habit Tracker", font=("Segoe UI", 16, "bold"))
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 15))

        ttk.Label(main_frame, text="Date:").grid(row=1, column=0, sticky="w", pady=6)
        self.date_entry = ttk.Entry(main_frame, width=15, font=("Segoe UI", 11))
        self.date_entry.grid(row=1, column=1, sticky="w", pady=6)
        today_str = datetime.now().strftime("%Y-%m-%d")
        self.date_entry.insert(0, today_str)
        self.date_entry.config(state='readonly')

        ttk.Label(main_frame, text="Mood (1-5):").grid(row=2, column=0, sticky="w", pady=6)
        self.mood_spinbox = tk.Spinbox(main_frame, from_=1, to=5, width=8, font=("Segoe UI", 11))
        self.mood_spinbox.grid(row=2, column=1, sticky="w", pady=6)
        self.mood_spinbox.delete(0, "end")
        self.mood_spinbox.insert(0, "3")  

        ttk.Label(main_frame, text="Exercise:").grid(row=3, column=0, sticky="w", pady=6)
        self.exercise_combo = ttk.Combobox(main_frame, values=["yes", "no"], state="readonly", width=8, font=("Segoe UI", 11))
        self.exercise_combo.grid(row=3, column=1, sticky="w", pady=6)
        self.exercise_combo.set('no')
        
        ttk.Label(main_frame, text="Reading:").grid(row=4, column=0, sticky="w", pady=6)
        self.reading_combo = ttk.Combobox(main_frame, values=["yes", "no"], state="readonly", width=8, font=("Segoe UI", 11))
        self.reading_combo.grid(row=4, column=1, sticky="w", pady=6)
        self.reading_combo.set('no')

        ttk.Label(main_frame, text="Meditation:").grid(row=5, column=0, sticky="w", pady=6)
        self.meditation_combo = ttk.Combobox(main_frame, values=["yes", "no"], state="readonly", width=8, font=("Segoe UI", 11))
        self.meditation_combo.grid(row=5, column=1, sticky="w", pady=6)
        self.meditation_combo.set('no')

        ttk.Label(main_frame, text="Notes:").grid(row=6, column=0, sticky="nw", pady=6)
        self.notes_entry = tk.Text(main_frame, width=35, height=4, font=("Segoe UI", 11), wrap=tk.WORD)
        self.notes_entry.grid(row=6, column=1, columnspan=2, sticky="w", pady=6)

        btn_frame = ttk.Frame(main_frame)
        btn_frame.grid(row=7, column=0, columnspan=3, pady=15)
        ttk.Button(btn_frame, text="Add Entry", command=self.add_entry).grid(row=0, column=0, padx=10)
        ttk.Button(btn_frame, text="View Mood Chart", command=lambda: plot_mood_trend(CSV_FILE)).grid(row=0, column=1, padx=10)
        ttk.Button(btn_frame, text="View Habit Chart", command=lambda: plot_habit_consistency(CSV_FILE)).grid(row=0, column=2, padx=10)
        ttk.Button(btn_frame, text="View All Entries", command=self.view_entries).grid(row=0, column=3, padx=10)

    def send_reminder(self):
        notification.notify(
            title="Mood & Habit Tracker",
            message="Don't forget to log your mood and habits today!",
            app_name="Mood Tracker"
        )

    def add_entry(self):
        date = self.date_entry.get()
        mood = self.mood_spinbox.get()

        if mood not in ["1", "2", "3", "4", "5"]:
            messagebox.showerror("Error", "Mood must be a number from 1 to 5.")
            return

        exercise = self.exercise_combo.get()
        reading = self.reading_combo.get()
        meditation = self.meditation_combo.get()
        notes = self.notes_entry.get("1.0", END).strip()

        for habit, val in [("Exercise", exercise), ("Reading", reading), ("Meditation", meditation)]:
            if val not in ("yes", "no"):
                messagebox.showerror("Error", f"{habit} must be 'yes' or 'no'.")
                return

        with open(CSV_FILE, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([date, mood, exercise, reading, meditation, notes])

        messagebox.showinfo("Success", "Entry Saved!")
        self.clear_fields()

    def clear_fields(self):
        self.mood_spinbox.delete(0, "end")
        self.mood_spinbox.insert(0, "3")
        self.exercise_combo.set('no')
        self.reading_combo.set('no')
        self.meditation_combo.set('no')
        self.notes_entry.delete("1.0", END)

    def view_entries(self):
        entries_window = Toplevel(self.root)
        entries_window.title("All Entries")
        entries_window.geometry("650x400")
        entries_window.configure(bg="#f0f4f8")

        style = ttk.Style(entries_window)
        style.configure("TLabel", background="#f0f4f8", font=("Segoe UI", 10))

        text_area = Text(entries_window, wrap="none", font=("Segoe UI", 10))
        scrollbar = Scrollbar(entries_window, command=text_area.yview)
        text_area.configure(yscrollcommand=scrollbar.set)

        scrollbar.pack(side=RIGHT, fill=Y)
        text_area.pack(side=LEFT, fill=BOTH, expand=True)

        try:
            with open(CSV_FILE, "r") as file:
                reader = csv.reader(file)
                text_area.insert(END, "Date Mood Exercise Reading Meditation Notes\n")
                text_area.insert(END, "-" * 80 + "\n")
                for row in reader:
                    if row:
                        date, mood, exercise, reading, meditation, notes = row
                        line = f"{date} {mood:>5} {exercise:>8} {reading:>7} {meditation:>10} {notes}\n"
                        text_area.insert(END, line)
        except FileNotFoundError:
            text_area.insert(END, "No entries found.")

if __name__ == "__main__":
    root = tk.Tk()
    app = MoodHabitTrackerApp(root)
    root.mainloop()




