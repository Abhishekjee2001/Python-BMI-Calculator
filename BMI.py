import tkinter as tk
from tkinter import messagebox
import datetime
import json
import matplotlib.pyplot as plt

# =========================
# BMI LOGIC (COMMON)
# =========================

def calculate_bmi(weight, height):
    return round(weight / (height ** 2), 2)

def bmi_category(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif 18.5 <= bmi < 25:
        return "Normal"
    elif 25 <= bmi < 30:
        return "Overweight"
    else:
        return "Obese"

# =========================
# BEGINNER VERSION (CLI)
# =========================

def bmi_cli():
    print("---- BMI CALCULATOR (CLI) ----")
    try:
        weight = float(input("Enter weight (kg): "))
        height = float(input("Enter height (m): "))

        if weight <= 0 or height <= 0:
            raise ValueError

        bmi = calculate_bmi(weight, height)
        category = bmi_category(bmi)

        print(f"\nYour BMI is: {bmi}")
        print(f"Category: {category}")

    except ValueError:
        print("❌ Invalid input. Please enter valid numbers.")

# Uncomment below line to run CLI version
# bmi_cli()

# =========================
# ADVANCED VERSION (GUI)
# =========================

DATA_FILE = "bmi_data.json"

def save_data(weight, height, bmi):
    data = []
    try:
        with open(DATA_FILE, "r") as f:
            data = json.load(f)
    except:
        pass

    data.append({
        "date": str(datetime.date.today()),
        "weight": weight,
        "height": height,
        "bmi": bmi
    })

    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)

def show_graph():
    try:
        with open(DATA_FILE, "r") as f:
            data = json.load(f)

        dates = [d["date"] for d in data]
        bmis = [d["bmi"] for d in data]

        plt.plot(dates, bmis, marker="o")
        plt.title("BMI Trend Over Time")
        plt.xlabel("Date")
        plt.ylabel("BMI")
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()

    except:
        messagebox.showerror("Error", "No data found!")

def calculate_gui():
    try:
        weight = float(weight_entry.get())
        height = float(height_entry.get())

        if weight <= 0 or height <= 0:
            raise ValueError

        bmi = calculate_bmi(weight, height)
        category = bmi_category(bmi)

        result_label.config(
            text=f"BMI: {bmi}\nCategory: {category}"
        )

        save_data(weight, height, bmi)

    except ValueError:
        messagebox.showerror("Invalid Input", "Enter valid weight and height.")

# =========================
# GUI WINDOW
# =========================

root = tk.Tk()
root.title("BMI Calculator")
root.geometry("350x400")

tk.Label(root, text="BMI Calculator", font=("Arial", 18, "bold")).pack(pady=10)

tk.Label(root, text="Weight (kg)").pack()
weight_entry = tk.Entry(root)
weight_entry.pack(pady=5)

tk.Label(root, text="Height (m)").pack()
height_entry = tk.Entry(root)
height_entry.pack(pady=5)

tk.Button(
    root, text="Calculate BMI",
    command=calculate_gui,
    bg="#4CAF50", fg="white"
).pack(pady=15)

result_label = tk.Label(root, text="", font=("Arial", 12))
result_label.pack(pady=10)

tk.Button(
    root, text="Show BMI Trend",
    command=show_graph,
    bg="#2196F3", fg="white"
).pack(pady=10)

tk.Label(
    root,
    text="Data stored locally\n(JSON file)",
    font=("Arial", 9)
).pack(pady=10)

root.mainloop()
