import csv


def load_csv(file_path):
    records = []

    with open(file_path, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            records.append(row)

    return records


def get_disease_info(disease_name, metadata_records):
    for record in metadata_records:
        if record["disease"].strip().lower() == disease_name.strip().lower():
            return record

    return None


def get_description(disease_name, description_records):
    for record in description_records:
        if record["Disease"].strip().lower() == disease_name.strip().lower():
            return record["Description"]

    return None