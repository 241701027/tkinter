import tkinter as tk
from tkinter import messagebox

# -----------------------------------
# Simple local weather data (no API)
# -----------------------------------
weather_data = {
    "chennai": {"temp": 33, "humidity": 70, "desc": "Hot and sunny"},
    "mumbai": {"temp": 30, "humidity": 80, "desc": "Humid and cloudy"},
    "delhi": {"temp": 27, "humidity": 60, "desc": "Warm with smog"},
    "london": {"temp": 18, "humidity": 75, "desc": "Cool and rainy"},
    "new york": {"temp": 22, "humidity": 65, "desc": "Mild and breezy"},
    "tokyo": {"temp": 20, "humidity": 68, "desc": "Partly cloudy"},
    "sydney": {"temp": 25, "humidity": 55, "desc": "Sunny and pleasant"},
}

# -----------------------------------
# Function to display weather
# -----------------------------------
def get_weather():
    city = city_entry.get().strip().lower()
    if not city:
        messagebox.showwarning("Input Error", "Please enter a city name.")
        return

    if city in weather_data:
        info = weather_data[city]
        city_label.config(text=city.capitalize())
        temp_label.config(text=f"{info['temp']}°C")
        condition_label.config(text=info['desc'])
        humidity_label.config(text=f"Humidity: {info['humidity']}%")
    else:
        messagebox.showerror("Not Found", f"No data found for '{city}'")

# -----------------------------------
# Tkinter UI Setup
# -----------------------------------
root = tk.Tk()
root.title("🌤 Simple Weather App")
root.geometry("400x450")
root.resizable(False, False)
root.configure(bg="#cce6ff")

# Header
header = tk.Label(root, text="Weather Finder", font=("Arial", 22, "bold"), fg="#004080", bg="#cce6ff")
header.pack(pady=20)

# Input Frame
input_frame = tk.Frame(root, bg="#cce6ff")
input_frame.pack(pady=10)

city_entry = tk.Entry(input_frame, font=("Arial", 14), width=20, relief="flat", justify="center")
city_entry.grid(row=0, column=0, padx=10, ipady=6)
city_entry.focus()

search_button = tk.Button(
    input_frame,
    text="Search",
    font=("Arial", 12, "bold"),
    bg="#007acc",
    fg="white",
    relief="flat",
    padx=15,
    pady=5,
    activebackground="#005f99",
    command=get_weather
)
search_button.grid(row=0, column=1)

# Result Frame
card = tk.Frame(root, bg="white", width=350, height=250, relief="flat")
card.pack(pady=25)
card.pack_propagate(False)

city_label = tk.Label(card, text="", font=("Arial", 18, "bold"), fg="#003366", bg="white")
city_label.pack(pady=(10, 5))

temp_label = tk.Label(card, text="", font=("Arial", 28, "bold"), fg="#007acc", bg="white")
temp_label.pack(pady=(5, 0))

condition_label = tk.Label(card, text="", font=("Arial", 14), fg="#333333", bg="white")
condition_label.pack(pady=(0, 5))

humidity_label = tk.Label(card, text="", font=("Arial", 12), fg="#666666", bg="white")
humidity_label.pack()

# Footer
footer = tk.Label(root, text="(Offline Demo App)", bg="#cce6ff", fg="#666666", font=("Arial", 9))
footer.pack(side="bottom", pady=10)

root.mainloop()
