from pathlib import Path


def dataset_files(dataset):
    return sorted(Path(f"Project3Dataset-{dataset}").iterdir())


def read_records(path):
    with path.open("rb") as file:
        while record := file.read(40):
            yield record


def random_value(record):
    return int(record[-7:-3])


def first_two_columns(record):
    record_id, name, _ = record.decode("ascii").split(", ", 2)
    return record_id, name
