values = input("Enter values: ")
target = int(input("Enter target: "))


count = 0
found = False

for i, num in enumerate(values):
    if target == num:
        # count += 1
        print(count)

        print(f"found at the index of{i}")
        found = True
        continue
    if not found:
        print("Target not found")