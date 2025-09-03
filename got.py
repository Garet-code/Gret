my_list = []  # Step 1: Create an empty list

# Step 2: Collect inputs in a loop.
while True:
    val = input("Enter a list element (or press Enter to finish): ")
    if val == "":  # If the user presses Enter without typing a number
        break  # Exit the loop
    my_list.append(float(val))  # Add the number to the list as a float

# Step 3: Bubble sort
swapped = True
while swapped:
    swapped = False
    for i in range(len(my_list) - 1):
        if my_list[i] > my_list[i + 1]:
            swapped = True
            my_list[i], my_list[i + 1] = my_list[i + 1], my_list[i]

# Step 4: Print the sorted list
print("\nSorted:")
print(my_list)
