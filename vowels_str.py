def count_vowel(name):
    count = 0
    for i in range(len(name)):
        if name[i]=="a" or name[i]=="e" or name[i]=="i" or name[i]=="o" or name[i]=="u":
            count += 1
    print("vowels count:",count)

count_vowel("compression")
count_vowel("vaction")