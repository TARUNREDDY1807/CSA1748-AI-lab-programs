my_list = [1, [2, 3], 4]
print("Length:", len(my_list))
print("Concatenation:", my_list + [5])
print("Membership:", 2 in my_list)
print("Iteration:")
for item in my_list:
    print(item)
print("Indexing:", my_list[1])
print("Slicing:", my_list[1:])