def matching(words):
    counter = 0
    list = []
    for word in words:
        if len(word) > 1 and word[0] == word[-1]:
            counter += 1
            list.append(word)

    print("The matching words are" , list)
    return counter
    
words = matching(["abc" , "cgc" , "brb" , "ggh" , "191"])
print("The number of words matching the requirement are" , words)