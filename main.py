from mapper import mapper
from partitioner import partition
from reducer import reducer

# Read Input File
with open("input.txt", "r") as file:
    lines = file.readlines()

# Split into two chunks
mid = len(lines) // 2

chunk1 = lines[:mid]
chunk2 = lines[mid:]

# Mapper Phase
mapped1 = mapper(chunk1)
mapped2 = mapper(chunk2)

mapped_data = mapped1 + mapped2

# Partition Phase
partitions = partition(mapped_data)

print("----- Partition Output -----")

for p in partitions:
    print(f"\nPartition {p}")

    for item in partitions[p]:
        print(item)

# Reducer Phase
print("\n----- Final Output -----")

for p in partitions:

    result = reducer(partitions[p])

    for key in sorted(result):
        print(key, result[key])