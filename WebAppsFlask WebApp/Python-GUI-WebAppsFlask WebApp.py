from flask import Flask, request

app = Flask(__name__)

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

@app.route('/weather')
def get_weather():
    city = request.args.get('city', '').strip().lower()

    if not city:
        return "Please provide a city using ?city=CityName", 400

    if city in jordan_cities:
        return f"Sunny in {city.capitalize()} - A city in Jordan."
    elif city in middle_east_capitals:
        return f"Sunny in {city.capitalize()} - One of the Middle Eastern capitals."
    elif city in european_capitals:
        return f"Raining in {city.capitalize()} - A European capital."
    else:
        return f"Weather unknown in {city.capitalize()}."

if __name__ == "__main__":
    app.run(debug=True)