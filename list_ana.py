user_input = input("Enter number: ").split()
numbers = list(map(int, user_input))
print(numbers)


smallest = numbers[0]
largest = numbers[0]

total = 0

smallest_ind = 0
largest_ind = 0


for i, num in enumerate(numbers):

    total += num
    if num < smallest:
        smallest = num
        smallest_ind = i



    if num > largest:
        largest = num
        largest_ind = i


    average = total/ len(numbers)
    print(f"Smallest:{smallest} at the index of{smallest_ind}")
    print(f"Largest:{largest} at the index of{largest_ind}")
    print(f"Total: {total}")
    print(f"Average: {average}")

    
