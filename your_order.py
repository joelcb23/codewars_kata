def order(sentence):
    words = sentence.split()
    count = 1
    new_words = ""
    flag = True
    while flag == True:
        for i in words:
            if str(count) in i:
                new_words += i + " "
                count += 1
        if count == len(words)+1:
            flag = False
    return new_words.strip()


print(order("4of Fo1r pe6ople g3ood th5e the2"))
print(order(""))
