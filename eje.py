from tkinter import *
import requests
from datetime import date


def cat():
    ve = Toplevel(app)
    ve.title("Dato curioso de gato")
    ve.geometry("300x150")

    url = "https://catfact.ninja/fact"
    response = requests.get(url).json()
    dato = response["fact"]

    datol = Label(ve, text=dato, wraplength=280, justify="left", font=("Arial", 12))
    datol.pack(pady=20)


def acH():
    url = "https://timeapi.io/api/time/current/zone?timeZone=America%2FGuatemala"
    data = requests.get(url).json()
    hora = data["hour"]
    min = data["minute"]
    seg = data["seconds"]

    hc = f"La hora actual es: {hora:02d}:{min:02d}:{seg:02d}"
    horal.config(text=hc)

    app.after(1000, acH)

def clim():
    url = "https://api.open-meteo.com/v1/forecast?latitude=14.83&longitude=-91.52&current_weather=true"
    data = requests.get(url).json()
    clima = data["current_weather"]#extrae solo los datos del clima en el json

    temp = clima["temperature"]
    vie = clima["windspeed"]
    est = clima["weathercode"]

    et = {
        0: "despejado",
        1: "supongo que esta despejado",
        2: "parcialmente nublado",
        3: "nublado",
        45: "niebla",
        61: "lluvia ligera",
        63: "lluvia moderada",
        65: "lluvia fuerte"
    }.get(est, "condicion desconocida")

    tc = f" temp: {temp}°C\n viento: {vie} Km/h\n clima: {et}"
    cl.config(text = tc)

app =Tk()
app.title("aplicacion de hora y clima")
app.geometry("350x350")
app.resizable(width=False, height=False)

fe = date.today()
fe = Label(app, text=f"fecha de hoy: {fe}", font=("Arial", 12), fg="green")
fe.grid(row=2, column=0, columnspan=2, pady=10)

horal = Label(app, text="", font=("Arial", 14), fg="orange")
horal.grid(row=3, column=0, columnspan=2, pady=10)

cl = Label(app, text = "", font = ("Arial", 14), fg = "blue")
cl.grid(row = 4, column = 0, columnspan = 2, pady = 10)

bg = Button(app, text="datos sobre gatos", command=cat, font=("Arial", 12), bg="lightgray")
bg.grid(row=5, column=0, columnspan=2, pady=10)

bc = Button(app, text = "actualizar clima", command = clim, font = ("Arial", 12), bg = "skyblue")
bc.grid(row = 6, column = 0, columnspan = 2, pady= 10)

acH()
clim()


app.mainloop()