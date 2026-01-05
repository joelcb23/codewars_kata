def unique_in_order(sequence):
    pointer = None
    sequence_tem = []
    for i in sequence:
        if i != pointer:
            pointer = i
            sequence_tem.append(i)
    return sequence_tem


print(unique_in_order('AAAABBBCCDAABBB'))  # == ['A', 'B', 'C', 'D', 'A', 'B']
print(unique_in_order('ABBCcAD'))         # == ['A', 'B', 'C', 'c', 'A', 'D']
print(unique_in_order([1, 2, 2, 3, 3]))   # == [1, 2, 3]
print(unique_in_order((1, 2, 2, 3, 3)))   # == [1, 2, 3]
