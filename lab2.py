data = [10, "hello", 3.14, 20, "python", 2.71, 50]

ints = []
floats = []
strings = []

for item in data:
    if isinstance(item, int):
        ints.append(item)
    elif isinstance(item, float):
        floats.append(item)
    else:
        strings.append(item)

print("Integers:", ints, "Count:", len(ints))
print("Floats:", floats, "Count:", len(floats))
print("Strings:", strings, "Count:", len(strings))