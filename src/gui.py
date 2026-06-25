import tkinter as tk
from tkinter import ttk, messagebox
from predict import predict_delay
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

# ------------------ Prediction Function ------------------ #
def get_prediction():
    try:
        input_data = {
            "DayOfWeek": int(day_var.get()),
            "DepTime": float(dep_entry.get()),
            "ArrTime": float(arr_entry.get()),
            "CRSArrTime": float(crs_entry.get()),
            "ActualElapsedTime": float(elapsed_entry.get()),
            "Distance": float(distance_entry.get()),
            "TaxiIn": float(taxiin_entry.get()),
            "TaxiOut": float(taxiout_entry.get())
        }

        result = predict_delay(input_data)

        result_label.config(
            text=f"Predicted Delay: {round(result, 2)} minutes",
            fg="#00ffcc"
        )

    except ValueError:
        messagebox.showerror("Input Error", "Please enter valid numeric values.")


# ------------------ Autofill Sample ------------------ #
def autofill():
    day_var.set("3")
    dep_entry.delete(0, tk.END)
    dep_entry.insert(0, "1030")

    arr_entry.delete(0, tk.END)
    arr_entry.insert(0, "1230")

    crs_entry.delete(0, tk.END)
    crs_entry.insert(0, "1215")

    elapsed_entry.delete(0, tk.END)
    elapsed_entry.insert(0, "120")

    distance_entry.delete(0, tk.END)
    distance_entry.insert(0, "500")

    taxiin_entry.delete(0, tk.END)
    taxiin_entry.insert(0, "5")

    taxiout_entry.delete(0, tk.END)
    taxiout_entry.insert(0, "10")


# ------------------ Visualization Inside GUI ------------------ #
def show_graph():
    df = pd.read_csv("../data/flights.csv")
    df = df[['Distance', 'ArrDelay']].dropna()

    fig = plt.Figure(figsize=(5, 4))
    ax = fig.add_subplot(111)
    ax.scatter(df['Distance'], df['ArrDelay'])
    ax.set_title("Distance vs Delay")
    ax.set_xlabel("Distance")
    ax.set_ylabel("Delay")

    canvas = FigureCanvasTkAgg(fig, master=graph_frame)
    canvas.draw()
    canvas.get_tk_widget().pack()


# ------------------ Window ------------------ #
root = tk.Tk()
root.title("Airline Delay Predictor Pro")
root.geometry("750x600")
root.configure(bg="#1e1e2f")

# ------------------ Title ------------------ #
tk.Label(root, text="✈ Airline Delay Predictor",
         font=("Arial", 18, "bold"),
         bg="#1e1e2f", fg="white").pack(pady=10)

# ------------------ Main Frame ------------------ #
main_frame = tk.Frame(root, bg="#1e1e2f")
main_frame.pack()

# ------------------ Input Function ------------------ #
def create_input(label, row):
    tk.Label(main_frame, text=label,
             bg="#1e1e2f", fg="white").grid(row=row, column=0, padx=10, pady=5)

    entry = tk.Entry(main_frame)
    entry.grid(row=row, column=1, padx=10, pady=5)
    return entry

# ------------------ Inputs ------------------ #

# Dropdown for Day
tk.Label(main_frame, text="Day of Week",
         bg="#1e1e2f", fg="white").grid(row=0, column=0)

day_var = tk.StringVar()
day_dropdown = ttk.Combobox(main_frame, textvariable=day_var,
                           values=["1","2","3","4","5","6","7"])
day_dropdown.grid(row=0, column=1)

dep_entry = create_input("Departure Time (HHMM)", 1)
arr_entry = create_input("Arrival Time (HHMM)", 2)
crs_entry = create_input("Scheduled Arrival", 3)
elapsed_entry = create_input("Elapsed Time", 4)
distance_entry = create_input("Distance", 5)
taxiin_entry = create_input("Taxi In", 6)
taxiout_entry = create_input("Taxi Out", 7)

# ------------------ Buttons ------------------ #
btn_frame = tk.Frame(root, bg="#1e1e2f")
btn_frame.pack(pady=15)

tk.Button(btn_frame, text="Predict",
          command=get_prediction,
          bg="#4CAF50", fg="white",
          width=12).grid(row=0, column=0, padx=10)

tk.Button(btn_frame, text="Autofill",
          command=autofill,
          bg="#FF9800", fg="white",
          width=12).grid(row=0, column=1, padx=10)

tk.Button(btn_frame, text="Show Graph",
          command=show_graph,
          bg="#2196F3", fg="white",
          width=12).grid(row=0, column=2, padx=10)

# ------------------ Result ------------------ #
result_label = tk.Label(root, text="",
                        font=("Arial", 14, "bold"),
                        bg="#1e1e2f", fg="white")
result_label.pack(pady=10)

# ------------------ Graph Frame ------------------ #
graph_frame = tk.Frame(root, bg="#1e1e2f")
graph_frame.pack(pady=10)

# ------------------ Run ------------------ #
root.mainloop()