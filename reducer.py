from collections import defaultdict

def reducer(partition):

    result = defaultdict(int)

    for key, value in partition:
        result[key] += value

    return result