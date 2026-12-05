from dataset import dataset_files, first_two_columns, random_value, read_records


def hash_join():
    buckets = [[] for _ in range(50)]

    for path in dataset_files("A"):
        for record in read_records(path):
            buckets[random_value(record) % 50].append(record)

    for path in dataset_files("B"):
        for record_b in read_records(path):
            value_b = random_value(record_b)
            columns_b = first_two_columns(record_b)

            for record_a in buckets[value_b % 50]:
                if random_value(record_a) == value_b:
                    print(*first_two_columns(record_a), *columns_b, sep=", ")
