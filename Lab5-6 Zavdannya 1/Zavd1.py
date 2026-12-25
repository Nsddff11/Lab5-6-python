import csv
import json
import requests

URL = "https://api.worldbank.org/v2/country/UA/indicator/SP.DYN.LE00.IN?date=1991:2019&format=json&per_page=100"
JSON_FILE = "life_expectancy_ua.json"
CSV_FILE = "life_expectancy_ua.csv"


def fetch_data(url):
    try:
        response = requests.get(url, timeout=15)
        if response.status_code != 200:
            print(f"Помилка запиту. Код відповіді: {response.status_code}")
            return None
        return response.json()
    except requests.RequestException as e:
        print(f"Помилка з'єднання: {e}")
        return None


def save_json(data, filename):
    try:
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        print(f"JSON збережено у {filename}")
    except OSError as e:
        print(f"Помилка запису {filename}: {e}")


def convert_json_to_csv(json_data, csv_filename):
    if not isinstance(json_data, list) or len(json_data) < 2 or not json_data[1]:
        print("Некоректна структура JSON-даних.")
        return

    rows = []
    for item in json_data[1]:
        rows.append({
            "Country": item["country"]["value"],
            "Country Code": item["countryiso3code"],
            "Indicator": item["indicator"]["value"],
            "Year": int(item["date"]),
            "Value": item["value"]
        })

    rows.sort(key=lambda r: r["Year"])

    try:
        with open(csv_filename, "w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(
                f,
                fieldnames=["Country", "Country Code", "Indicator", "Year", "Value"],
                delimiter=";"
            )
            writer.writeheader()
            writer.writerows(rows)
        print(f"CSV збережено у {csv_filename}")
    except OSError as e:
        print(f"Помилка запису {csv_filename}: {e}")


def print_file_content(filename, title):
    print(f"\n--- {title} ({filename}) ---")
    try:
        with open(filename, "r", encoding="utf-8") as f:
            print(f.read())
    except OSError as e:
        print(f"Не вдалося відкрити {filename}: {e}")


def main():
    data = fetch_data(URL)
    if data is None:
        return
    save_json(data, JSON_FILE)
    convert_json_to_csv(data, CSV_FILE)
    print_file_content(JSON_FILE, "Вміст JSON")
    print_file_content(CSV_FILE, "Вміст CSV")


if __name__ == "__main__":
    main()