from dataset import dataset_files, random_value, read_records


def nested_loop_join():
    count = 0
    files_b = dataset_files("B")

    for path_a in dataset_files("A"):
        block_a = [(record, random_value(record)) for record in read_records(path_a)]

        for path_b in files_b:
            for record_b in read_records(path_b):
                value_b = random_value(record_b)
                for _, value_a in block_a:
                    if value_a > value_b:
                        count += 1

        # Release this block before loading the next one.
        block_a.clear()

    return count
