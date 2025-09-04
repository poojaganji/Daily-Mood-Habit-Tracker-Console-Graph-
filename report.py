import pandas as pd
import matplotlib.pyplot as plt

def plot_mood_trend(csv_file):
    try:
        df = pd.read_csv(csv_file, header=0)
        if df.empty:
            print("No data available to plot mood trend.")
            return
        df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
        df["Mood"] = pd.to_numeric(df["Mood"], errors="coerce")

        df = df.dropna(subset=["Date", "Mood"]).sort_values(by="Date")

        plt.figure(figsize=(8,4))
        plt.plot(df["Date"], df["Mood"], marker='o', color='blue')
        plt.title("Mood Trend Over Time")
        plt.xlabel("Date")
        plt.ylabel("Mood (1-5)")
        plt.grid(True)
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()
    except Exception as e:
        print("Error generating mood chart:", e)

def plot_habit_consistency(csv_file):
    try:
        df = pd.read_csv(csv_file, header=0)
        if df.empty:
            print("No data available to plot habit consistency.")
            return
        habits = ["Exercise", "Reading", "Meditation"]
        consistency = {}
        for habit in habits:
            if habit in df.columns:
                count = (df[habit].str.lower() == "yes").sum()
                consistency[habit] = count

        plt.figure(figsize=(6,4))
        plt.bar(consistency.keys(), consistency.values(), color=["orange", "green", "purple"])
        plt.title("Habit Consistency")
        plt.xlabel("Habit")
        plt.ylabel("Days Completed")
        plt.tight_layout()
        plt.show()
    except Exception as e:
        print("Error generating habit chart:", e)

if __name__ == "__main__":
    csv_file = "mood_tracker.csv"
    plot_mood_trend(csv_file)
    plot_habit_consistency(csv_file)

