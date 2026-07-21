from collections import defaultdict

def partition(mapped_data, reducers=2):

    partitions = defaultdict(list)

    for key, value in mapped_data:

        reducer = hash(key) % reducers

        partitions[reducer].append((key, value))

    return partitions