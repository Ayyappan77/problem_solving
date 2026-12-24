def alphabet_first(names):
    if names is None or len(names)==0:
       print("Invalid")
    else:
        min = names[0]
        for i in range(len(names)):
            if min > names[i]:
                min = names[i]
        print(min)

alphabet_first(["apple","alpha","orange","mango","grapes"])
alphabet_first([])
alphabet_first(None)