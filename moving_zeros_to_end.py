def move_zeros(lst):
    # First, the for loop to get the value from the list (doesn't use index or range)
    for i in lst:
        # If the value is 0, remove it from the list
        if i == 0:
            lst.remove(i)
            # Append 0 to the end of the list
            lst.append(i)
    return lst


print(move_zeros([1, 0, 1, 2, 0, 1, 3]))
