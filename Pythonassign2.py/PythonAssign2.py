# No 1: Creation of empty list
my_list = []

# No 2: Appending element to my_list
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)

# No 3: Insertion of value 15 at the second position
my_list.insert(1, 15)  # Inserting 15 at index 1

# No 4: Extension of my_list with another list
my_list.extend([50, 60, 70])

# No 5: Removal of the last element
my_list.pop()  # Removes the last element (70)

# No 6: Sorting the list in ascending order
my_list.sort()  # Sorts the list in ascending order

# No 7: Finding and printing of the index of value 30
index_of_30 = my_list.index(30)  # Finds the index of value 30
print("Index of 30:", index_of_30)  # Prints the index of value 30

# No 8: Printing of the Final List
print("Final list:", my_list)

