def marks(mark):
    new_arr = []
    for i in range(len(mark)):
        if mark[i] >= 40 :
            new_arr.append(mark[i])
    print(new_arr)

marks([25, 65, 80, 35, 90, 40])