from pyscript import document
import matplotlib.pyplot as plt
import numpy as np

days = []
absences = []

def show(event):

    day = document.getElementById("day").value
    absence = document.getElementById("absence").value

    days.append(day)
    absences.append(int(absence))

    y = np.array(absences)

    plt.clf()
    plt.bar(days, y)

    plt.title("Attendance Tracker")
    plt.xlabel("Days")
    plt.ylabel("Absences")

    plt.show()