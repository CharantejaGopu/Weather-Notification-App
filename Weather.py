import tkinter as tk
from tkinter import messagebox, ttk
import requests
from plyer import notification

# ------------------------------
# CONFIGURATION
# ------------------------------
API_KEY = "ef5c02d22d24abbc0b5ae4413e4bbbee"  # 🔑 Replace with your key
# ------------------------------

# ---- Function to get weather ----
def get_weather():
    city = city_entry.get().strip()
    if not city:
        messagebox.showwarning("Input Error", "Please enter a city name!")
        return
    
    try:
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
        response = requests.get(url)
        data = response.json()
        
        if data["cod"] != 200:
            raise Exception(data.get("message", "Error fetching data"))
        
        temp = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        weather = data["weather"][0]["description"].title()
        
        result_text.set(f"🌡 Temperature: {temp}°C\n💧 Humidity: {humidity}%\n☁️ Condition: {weather}")
        
        # Show desktop notification
        notification.notify(
            title=f"🌦 Weather Update: {city.title()}",
            message=f"Temp: {temp}°C\nHumidity: {humidity}%\n{weather}",
            timeout=10
        )
        
    except Exception as e:
        messagebox.showerror("Error", f"Could not fetch weather.\n{e}")

# ---- Function to clear fields ----
def clear_data():
    city_entry.delete(0, tk.END)
    result_text.set("")

# ---- GUI Setup ----
root = tk.Tk()
root.title("🌤 Weather Notification App")
root.geometry("400x350")
root.resizable(False, False)
root.config(bg="#eaf6f6")

# ---- Title Frame ----
title_frame = tk.Frame(root, bg="#006d77", pady=10)
title_frame.pack(fill=tk.X)

title_label = tk.Label(title_frame, text="Weather Notification System", font=("Arial", 16, "bold"), fg="white", bg="#006d77")
title_label.pack()

# ---- Input Frame ----
input_frame = tk.Frame(root, bg="#eaf6f6", pady=20)
input_frame.pack()

city_label = tk.Label(input_frame, text="Enter City:", font=("Arial", 12, "bold"), bg="#eaf6f6")
city_label.grid(row=0, column=0, padx=10, pady=5)

city_entry = ttk.Entry(input_frame, width=25, font=("Arial", 12))
city_entry.grid(row=0, column=1, padx=10, pady=5)

# ---- Button Frame ----
button_frame = tk.Frame(root, bg="#eaf6f6", pady=10)
button_frame.pack()

get_button = ttk.Button(button_frame, text="Get Weather", command=get_weather)
get_button.grid(row=0, column=0, padx=10)

clear_button = ttk.Button(button_frame, text="Clear", command=clear_data)
clear_button.grid(row=0, column=1, padx=10)

exit_button = ttk.Button(button_frame, text="Exit", command=root.destroy)
exit_button.grid(row=0, column=2, padx=10)

# ---- Result Frame ----
result_frame = tk.LabelFrame(root, text="Weather Details", font=("Arial", 11, "bold"), bg="#f0fdfa", fg="#006d77", padx=15, pady=15)
result_frame.pack(padx=15, pady=15, fill=tk.BOTH)

result_text = tk.StringVar()
result_label = tk.Label(result_frame, textvariable=result_text, font=("Arial", 12), bg="#f0fdfa", justify=tk.LEFT)
result_label.pack()

# ---- Footer ----
footer_label = tk.Label(root, text="Powered by OpenWeatherMap", bg="#eaf6f6", font=("Arial", 9, "italic"))
footer_label.pack(side=tk.BOTTOM, pady=5)

root.mainloop()
