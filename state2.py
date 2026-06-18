from tkinter import *
from PIL import Image, ImageTk
import requests

# -------------------- Weather Data Function --------------------
def data_get():
    city = city_name.get()

    api_key = "7d60fec15d60ea4785ff6afb750394d3"  # Your API key
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}"
    data = requests.get(url).json()

    # Error handling
    if data.get("cod") != 200:
        w_label_1.config(text="N/A")
        d_label_1.config(text="Invalid City")
        t_label_1.config(text="N/A")
        p_label_1.config(text="N/A")
        h_label_1.config(text="N/A")
        ws_label_1.config(text="N/A")
        update_background("error", 0, "")
        return

    weather_main = data["weather"][0]["main"].lower()
    weather_desc = data["weather"][0]["description"].lower()

    temp_celsius = round(data["main"]["temp"] - 273.15, 2)
    pressure = data["main"]["pressure"]
    humidity = data["main"]["humidity"]
    wind_speed = data["wind"]["speed"]

    # Update labels
    w_label_1.config(text=weather_main.capitalize())
    d_label_1.config(text=weather_desc.capitalize())
    t_label_1.config(text=f"{temp_celsius} °C")
    p_label_1.config(text=f"{pressure} hPa")
    h_label_1.config(text=f"{humidity} %")
    ws_label_1.config(text=f"{wind_speed} m/s")

    # Update background
    update_background(weather_main, temp_celsius, weather_desc)


# -------------------- Background Update Function --------------------
def update_background(weather_main, temp, weather_desc):

    # Weather priority (real conditions)
    if "rain" in weather_desc or "drizzle" in weather_desc:
        image_path = r"C:\Users\HP\Desktop\rainy.jpg"

    elif "thunder" in weather_desc:
        image_path = r"C:\Users\HP\Desktop\storm.jpeg"

    elif "snow" in weather_desc:
        image_path = r"C:\Users\HP\Desktop\snow.webp"

    # Temperature-based backgrounds
    elif temp >= 35:
        image_path = r"C:\Users\HP\Desktop\sunny.jpg"   # HOT 🔥

    elif 25 <= temp < 35:
        image_path = r"C:\Users\HP\Desktop\ani.jpg"     # Warm ☀️

    elif 10 <= temp < 25:
        image_path = r"C:\Users\HP\Desktop\cloud.jpg"   # Mild ☁️

    else:
        image_path = r"C:\Users\HP\Desktop\snow.webp"   # Cold ❄️

    # Apply background
    bg = Image.open(image_path)
    bg = bg.resize(
        (win.winfo_screenwidth(), win.winfo_screenheight()),
        Image.LANCZOS
    )
    bg_photo = ImageTk.PhotoImage(bg)
    canvas.itemconfig(bg_canvas, image=bg_photo)
    canvas.image = bg_photo


# -------------------- Main Window --------------------
win = Tk()
win.title("Weather App")
win.state("zoomed")
win.configure(bg="black")

# Default Background
default_bg = Image.open(r"C:\Users\HP\Desktop\ani.jpg")
default_bg = default_bg.resize(
    (win.winfo_screenwidth(), win.winfo_screenheight()),
    Image.LANCZOS
)
default_bg_photo = ImageTk.PhotoImage(default_bg)

# Canvas
canvas = Canvas(win, width=win.winfo_screenwidth(), height=win.winfo_screenheight())
canvas.pack(fill="both", expand=True)
bg_canvas = canvas.create_image(0, 0, image=default_bg_photo, anchor="nw")

# Title
Label(
    win,
    text="WORLDWIDE WEATHER FORECAST",
    bg="black",
    fg="white",
    font=("Times New Roman", 50, "bold")
).place(relx=0.5, y=50, anchor="center")

# City Entry
city_name = StringVar()
city_entry = Entry(
    win,
    textvariable=city_name,
    font=("Times New Roman", 25),
    justify="center"
)
city_entry.place(relx=0.5, y=150, width=400, height=50, anchor="center")
city_entry.insert(0, "Enter City or State")

# Button
Button(
    win,
    text="Get Weather",
    bg="brown",
    fg="white",
    font=("Times New Roman", 25, "bold"),
    command=data_get
).place(relx=0.5, y=220, width=250, height=60, anchor="center")

# Labels
labels = [
    ("Weather:", 320, w_label_1 := Label(win, bg="black", fg="white", font=("Times New Roman", 30))),
    ("Description:", 400, d_label_1 := Label(win, bg="black", fg="white", font=("Times New Roman", 30))),
    ("Temperature:", 480, t_label_1 := Label(win, bg="black", fg="white", font=("Times New Roman", 30))),
    ("Pressure:", 560, p_label_1 := Label(win, bg="black", fg="white", font=("Times New Roman", 30))),
    ("Humidity:", 640, h_label_1 := Label(win, bg="black", fg="white", font=("Times New Roman", 30))),
    ("Wind Speed:", 720, ws_label_1 := Label(win, bg="black", fg="white", font=("Times New Roman", 30))),
]

for text, y, lbl in labels:
    Label(
        win,
        text=text,
        bg="black",
        fg="white",
        font=("Times New Roman", 30, "bold")
    ).place(relx=0.3, y=y, anchor="center")
    lbl.place(relx=0.6, y=y, anchor="center")

win.mainloop()
