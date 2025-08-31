from tkinter import *
import tkinter as tk
from tkinter import messagebox
from gtts import gTTS
from translate import Translator

GUI = Tk()
GUI.config(background="lightblue")
GUI.title("Jumbled Word Game")
GUI.geometry("500x400")

languages = {"French":"fr", "Dutch":"nl", "German":"de"}
lang = StringVar(value = "fr")
posy = 200
for k,v in languages.items():
    Radiobutton(GUI,text = k, variable =lang,value = v) .place (x = 130,y = posy)
    posy += 30

title = Label(GUI, text="Text To Speech - Translator",bg="lightblue", fg="navy",font=("Arial", 20, "bold"))
title.place(x=120, y=40)

text_entry = Entry(GUI, width=30, font=("Arial", 16), bg="light cyan", fg="navy")
text_entry.place(x=100, y=120)

submit_button = tk.Button(GUI, text="SUBMIT", width=12, highlightbackground="white", fg="navy", font=("Arial", 12, "bold"))
submit_button.place(x=250, y=230)

GUI.mainloop()
