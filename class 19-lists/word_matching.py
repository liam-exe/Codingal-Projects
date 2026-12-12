#checks whether first and last character of a word is the same
def match_words(words):
    ctr=0
    list=[]
    for word in words:
        if len(word)>1 and word[0]==word[-1]:
            ctr=ctr+1
            list.append(word)
            print("List of words with the first and last character being the same.")
    return ctr

count=match_words(['abc','cbc','cba','sbs'])
print("The number of words that have the first and last character being the same is",count)