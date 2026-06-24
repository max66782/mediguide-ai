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
        if record["disease"] == disease_name:
            return record

    return None