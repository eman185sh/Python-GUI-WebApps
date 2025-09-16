import tkinter as tk

middle_east_capitals = [
    "amman", "baghdad", "riyadh", "damascus", "beirut", "cairo", "muscat", "doha", "kuwait", "manama", "sanaa"
]

jordan_cities = [
    "irbid", "zarqa", "mafraq", "salt", "madaba", "karak", "tafilah", "maan", "aqaba", "ramtha",
    "jerash", "ajloun", "ruwaished", "sahab", "ma'an", "deir alla", "jubaiha", "naour",
    "shuneh", "shoubak", "um qais", "azraq", "hashimiyya", "muwaqqar"
]
european_capitals = [
    "tirana", "andorra la vella", "vienna", "minsk", "brussels", "sarajevo", "sofia", "zagreb",
    "nicosia", "prague", "copenhagen", "tallinn", "helsinki", "paris", "berlin", "athens",
    "budapest", "reykjavik", "dublin", "rome", "pristina", "riga", "vaduz", "vilnius",
    "luxembourg", "valletta", "chisinau", "monaco", "podgorica", "amsterdam", "skopje",
    "oslo", "warsaw", "lisbon", "bucharest", "moscow", "san marino", "belgrade", "bratislava",
    "ljubljana", "madrid", "stockholm", "bern", "kyiv", "london", "vatican city"
]
root = tk.Tk()
root.title("Weather App")
root.geometry("350x220")
def show_weather():
    city = entry.get().strip().lower()

    if city in jordan_cities:
        weather = f"Sunny in {city.capitalize()} – A city in Jordan."
    elif city in middle_east_capitals:
        weather = f"Sunny in {city.capitalize()} – One of the Middle Eastern capitals."
    elif city in european_capitals:
        weather = f"Raining in {city.capitalize()} – A European capital."
    else:
        weather = f"Weather unknown in {city.capitalize()}."

    label.config(text=weather)

entry = tk.Entry(root)
entry.pack(pady=10)
btn = tk.Button(root, text="Get Weather", command=show_weather)
btn.pack(pady=5)
label = tk.Label(root, text="", wraplength=300, justify="center")
label.pack(pady=10)

root.mainloop()