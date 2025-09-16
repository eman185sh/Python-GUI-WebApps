# from flask import Flask
# app = Flask(__name__)
# @app.route('/')
# def index():
#     return "hello world"
# if __name__ == "__main__":
#     app.run(debug=True)
# from tkinter import messagebox
import tkinter as tk
root = tk.Tk()
root.title("Hi")
root.geometry("300x300")
root.grid_rowconfigure(0, weight=1)

def say_hello():
    name = entry.get()[::-1].lower()
    label.config(text=f"Hello, {name}!")
entry = tk.Entry(root)
entry.pack()
btn = tk.Button(root, text="Say Hello", command=say_hello);btn.pack()
label = tk.Label(root, text="")
label.pack()
root.mainloop()