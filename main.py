import sys
from time import perf_counter

from hash_aggregation import hash_aggregate
from hash_join import hash_join
from nested_loop_join import nested_loop_join


HASH_JOIN_QUERY = (
    "SELECT A.Col1, A.Col2, B.Col1, B.Col2 FROM A, B WHERE A.RandomV = B.RandomV"
)
NESTED_LOOP_QUERY = "SELECT count(*) FROM A, B WHERE A.RandomV > B.RandomV"
AGGREGATION_QUERIES = {
    f"SELECT Col2, {function}(RandomV) FROM {dataset} GROUP BY Col2": (dataset, function)
    for dataset in ("A", "B")
    for function in ("SUM", "AVG")
}


def main():
    for line in sys.stdin:
        query = line.rstrip("\n")
        start = perf_counter()

        if query == HASH_JOIN_QUERY:
            hash_join()
        elif query == NESTED_LOOP_QUERY:
            print(nested_loop_join())
        elif query in AGGREGATION_QUERIES:
            dataset, function = AGGREGATION_QUERIES[query]
            hash_aggregate(dataset, function)
        else:
            continue

        elapsed_ms = (perf_counter() - start) * 1000
        print(f"Execution time: {elapsed_ms:.3f} ms", flush=True)


if __name__ == "__main__":
    main()
