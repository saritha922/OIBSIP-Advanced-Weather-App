import tkinter as tk
from tkinter import messagebox

from weather_api import get_weather


# -----------------------------
# Get Weather Function
# -----------------------------
def search_weather():
    city = city_entry.get().strip()

    if city == "":
        messagebox.showwarning(
            "Input Required",
            "Please enter a city name."
        )
        return

    try:
        data = get_weather(city)

        # Get weather information
        city_name = data["name"]
        temperature = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        description = data["weather"][0]["description"]
        wind_speed = data["wind"]["speed"]

        # Display result
        city_result.config(text=f"📍 {city_name}")

        temperature_result.config(
            text=f"🌡️ Temperature: {temperature:.1f} °C"
        )

        weather_result.config(
            text=f"☁️ Weather: {description.title()}"
        )

        humidity_result.config(
            text=f"💧 Humidity: {humidity}%"
        )

        wind_result.config(
            text=f"🌬️ Wind Speed: {wind_speed} m/s"
        )

    except Exception as error:
        messagebox.showerror(
            "Weather Error",
            str(error)
        )


# -----------------------------
# Clear Function
# -----------------------------
def clear_weather():
    city_entry.delete(0, tk.END)

    city_result.config(text="📍 City: --")

    temperature_result.config(
        text="🌡️ Temperature: --"
    )

    weather_result.config(
        text="☁️ Weather: --"
    )

    humidity_result.config(
        text="💧 Humidity: --"
    )

    wind_result.config(
        text="🌬️ Wind Speed: --"
    )


# -----------------------------
# Main Window
# -----------------------------
root = tk.Tk()

root.title("Advanced Weather App")
root.geometry("550x650")
root.resizable(False, False)

# Background
root.configure(bg="#EAF6FF")


# -----------------------------
# Title
# -----------------------------
title_label = tk.Label(
    root,
    text="🌦️ Advanced Weather App",
    font=("Segoe UI", 24, "bold"),
    bg="#EAF6FF",
    fg="#0F4C81"
)

title_label.pack(pady=25)


# -----------------------------
# Subtitle
# -----------------------------
subtitle_label = tk.Label(
    root,
    text="Get real-time weather information",
    font=("Segoe UI", 12),
    bg="#EAF6FF",
    fg="#555555"
)

subtitle_label.pack(pady=5)


# -----------------------------
# City Label
# -----------------------------
city_label = tk.Label(
    root,
    text="Enter City Name",
    font=("Segoe UI", 13, "bold"),
    bg="#EAF6FF",
    fg="#333333"
)

city_label.pack(pady=(25, 5))


# -----------------------------
# City Entry
# -----------------------------
city_entry = tk.Entry(
    root,
    font=("Segoe UI", 13),
    width=30,
    justify="center",
    relief="solid",
    bd=1
)

city_entry.pack(pady=5)


# -----------------------------
# Search Button
# -----------------------------
search_button = tk.Button(
    root,
    text="🔍 Get Weather",
    font=("Segoe UI", 12, "bold"),
    bg="#2196F3",
    fg="white",
    activebackground="#1976D2",
    activeforeground="white",
    width=20,
    relief="flat",
    cursor="hand2",
    command=search_weather
)

search_button.pack(pady=20)


# -----------------------------
# Result Card
# -----------------------------
result_frame = tk.Frame(
    root,
    bg="white",
    width=450,
    height=280,
    relief="ridge",
    bd=2
)

result_frame.pack(pady=10)
result_frame.pack_propagate(False)


# -----------------------------
# Results
# -----------------------------
city_result = tk.Label(
    result_frame,
    text="📍 City: --",
    font=("Segoe UI", 18, "bold"),
    bg="white",
    fg="#0F4C81"
)

city_result.pack(pady=20)


temperature_result = tk.Label(
    result_frame,
    text="🌡️ Temperature: --",
    font=("Segoe UI", 14, "bold"),
    bg="white",
    fg="#E65100"
)

temperature_result.pack(pady=8)


weather_result = tk.Label(
    result_frame,
    text="☁️ Weather: --",
    font=("Segoe UI", 13),
    bg="white",
    fg="#555555"
)

weather_result.pack(pady=8)


humidity_result = tk.Label(
    result_frame,
    text="💧 Humidity: --",
    font=("Segoe UI", 13),
    bg="white",
    fg="#1976D2"
)

humidity_result.pack(pady=8)


wind_result = tk.Label(
    result_frame,
    text="🌬️ Wind Speed: --",
    font=("Segoe UI", 13),
    bg="white",
    fg="#00897B"
)

wind_result.pack(pady=8)


# -----------------------------
# Clear Button
# -----------------------------
clear_button = tk.Button(
    root,
    text="🧹 Clear",
    font=("Segoe UI", 11, "bold"),
    bg="#607D8B",
    fg="white",
    width=15,
    relief="flat",
    cursor="hand2",
    command=clear_weather
)

clear_button.pack(pady=15)


# -----------------------------
# Footer
# -----------------------------
footer = tk.Label(
    root,
    text="Python • Tkinter • OpenWeatherMap API",
    font=("Segoe UI", 9, "italic"),
    bg="#EAF6FF",
    fg="#777777"
)

footer.pack(side="bottom", pady=10)


# -----------------------------
# Start Application
# -----------------------------
root.mainloop()


