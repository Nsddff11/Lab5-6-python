import csv

SOURCE_CSV = "life_expectancy_ua.csv"


def read_csv_data(filename):
    records = []
    try:
        with open(filename, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f, delimiter=";")
            for row in reader:
                if row["Value"] in ("", None, "None"):
                    continue
                try:
                    value = float(row["Value"])
                    year = int(row["Year"])
                    records.append({
                        "Country": row["Country"],
                        "Year": year,
                        "Value": value
                    })
                except ValueError:
                    continue
        return records
    except FileNotFoundError:
        print(f"Файл {filename} не знайдено!")
        return None
    except OSError as e:
        print(f"Помилка читання {filename}: {e}")
        return None


def find_min_max(records):
    if not records:
        return None, None
    min_rec = min(records, key=lambda r: r["Value"])
    max_rec = max(records, key=lambda r: r["Value"])
    return min_rec, max_rec


def save_results_csv(filename, min_rec, max_rec):
    try:
        with open(filename, "w", encoding="utf-8", newline="") as f:
            writer = csv.writer(f, delimiter=";")
            writer.writerow(["Type", "Country", "Year", "Value"])
            writer.writerow(["Min", min_rec["Country"], min_rec["Year"], min_rec["Value"]])
            writer.writerow(["Max", max_rec["Country"], max_rec["Year"], max_rec["Value"]])
        print(f"Результати збережено у {filename}")
    except OSError as e:
        print(f"Помилка запису {filename}: {e}")


def main():
    records = read_csv_data(SOURCE_CSV)
    if not records:
        return

    print("Зчитані дані:")
    for r in records:
        print(f"{r['Year']}: {r['Value']:.2f} р.")

    min_rec, max_rec = find_min_max(records)
    print(f"\nНайнижче значення: {min_rec['Value']:.2f} р. ({min_rec['Year']})")
    print(f"Найвище значення: {max_rec['Value']:.2f} р. ({max_rec['Year']})")

    out_name = input("\nВведіть назву нового CSV-файлу (Enter = min_max_ua.csv): ").strip()
    if not out_name:
        out_name = "min_max_ua.csv"
    elif not out_name.lower().endswith(".csv"):
        out_name += ".csv"

    save_results_csv(out_name, min_rec, max_rec)


if __name__ == "__main__":
    main()