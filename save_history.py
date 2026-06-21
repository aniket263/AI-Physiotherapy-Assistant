import csv
from datetime import datetime

def save_workout(exercise, reps):

    date = datetime.now().strftime("%d-%m-%Y")

    with open("history.csv", "a", newline="") as file:

        writer = csv.writer(file)

        writer.writerow([
            date,
            exercise,
            reps
        ])