from dataset import dataset_files, first_two_columns, random_value, read_records


def hash_aggregate(dataset, function):
    groups = {}

    for path in dataset_files(dataset):
        for record in read_records(path):
            _, name = first_two_columns(record)
            total, count = groups.get(name, (0, 0))
            groups[name] = (total + random_value(record), count + 1)

    for name, (total, count) in groups.items():
        result = total if function == "SUM" else total / count
        print(name, result, sep=", ")
