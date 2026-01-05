def expanded_form(num):
    num_splited = []
    count = [int(x) for x in str(num)]
    if len(count) >= 2:
        for i in range(len(count)):
            if count[i] != 0:
                num_splited.append(f"{count[i]}{(len(count)-i-1) * '0'}")
        return ' + '.join(num_splited)
    return str(num)


print(expanded_form(70304))  # Output: "70000 + 300 + 4"
print(expanded_form(12))     # Output: "10 + 2"
print(expanded_form(2))     # Output: "2"

# BEST PRACTICE
"""
def expanded_form(num):
    num = list(str(num))
    return ' + '.join(x + '0' * (len(num) - y - 1) for y,x in enumerate(num) if x != '0')
"""
