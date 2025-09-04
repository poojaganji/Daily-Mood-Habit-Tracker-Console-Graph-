### Daily Mood & Habit Tracker (Console + Graphs)

## objecive
A simple Python application with both command-line and GUI interfaces that enables users to track their daily mood and habits such as exercise, reading, and meditation. The app stores entries with dates and notes in a CSV file and supports visualization of mood trends and habit consistency.
----

## Features

-   Add daily entry:
    -   Mood (1--5 scale)
    -   Habits: Exercise, Reading, Meditation (Yes/No)
    -   Optional Notes
-   Save entries to CSV file
-   View all entries
-   Visualize data with charts:
    -   Mood trend over time (line chart)
    -   Habit consistency (bar chart)
-   Optional 
    -  GUI Using Tkinter
    -  Reminder with Notifications
    -  Export to Excel

----

##  Tech Stack

-   Python 3
-   Libraries:
    -   csv, datetime (data handling)
    -   pandas, matplotlib (data analysis & visualization)
    -   tkinter (GUI, optional)
    -   plyer (desktop notifications, optional)

----

##  Project Structure

    mood_tracker/
    │
    ├── main.py          # Console version (required)
    ├── report.py        # Graph generation
    ├── utils.py         # Helper functions
    ├── mood_tracker.csv # Data file (auto-created)
    ├── README.md        # Project guide or Documentation
    └── gui.py           # (Optional) GUI version with notifications

----

##  Installation & Setup
1. Clone the project or download the ZIP
2. Install dependencies:
```bash
pip install pandas matplotlib plyer
```
-----

##  How to Run
- Console Version (`main.py`)
Run:
```bash
python main.py
```

 You will see a **menu** like this in the terminal:

```
Mood & Habit Tracker
1. Add Entry
2. View All Entries
3. Visualize Data
4. Exit
```

- Option **1** → Add new mood & habits entry.  
- Option **2** → Display all entries from CSV.  
- Option **3** → Open charts (Mood trend + Habit consistency).  
- Option **4** → Exit the program.  

---
- Reports (report.py)

   -  Run:
       ```bash
        python report.py
       ```

   This will directly generate charts from your CSV file:

      - Mood Trend Over Time → Line chart showing mood values (1–5) across days.

      - Habit Consistency → Bar chart showing how many days each habit (Exercise, Reading, Meditation) was completed.

**Use this if you just want to quickly view reports without going through the menu or GUI.**

----

###  GUI Version (`gui.py`) (Optional Bonus)
Run:
```bash
python gui.py
```

 You will see a **window** with:  
- Title: **Daily Mood & Habit Tracker**  
- Inputs:  
  - Date (auto-filled)  
  - Mood (1–5)  
  - Exercise / Reading / Meditation (dropdown Yes/No)  
  - Notes (multi-line text box)  
- Buttons:  
  - **Add Entry** → Save data to CSV  
  - **View Mood Chart** → Line chart of mood trend  
  - **View Habit Chart** → Bar chart of habit consistency  
  - **View All Entries** → Popup window showing all saved entries  

Also, a **desktop notification** reminds you to log your data when the app launches.  

----

## Example Entry (CSV)

    Date,Mood,Exercise,Reading,Meditation,Notes
    2025-08-01,4,Yes,No,Yes,Felt energetic after gym

----

## Screenshots

- **Console Version**
![Console version](screenshots/console.jpg)

-  **Add Entry**
![Adding Entry](screenshots/Adding_Entry.jpg)

- **Viewing Entries**
![View Entries](screenshots/View_Entries.jpg)

- **Visualize Data**
![visualize](screenshots/visualize.jpg)
![Mood Trent Chart](screenshots/mood_trend.jpg)
![Habit Consistency Chart](screenshots/habit_chart.jpg)

- **Exit**
![EXit](screenshots/exit.jpg)

- **GUI Version**
![Gui Version](screenshots/GUI_Version.jpg)

----------------

## Learning Outcomes

-   File handling with CSV
-   Data analysis with pandas
-   Data visualization with matplotlib
-   GUI programming with tkinter (optional add-on)
-   Desktop notifications with plyer (optional add-on)

----

##  Optional Add-ons (Implemented)

-   GUI using Tkinter
-   Desktop notifications using plyer
