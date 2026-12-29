def between_add(arr):
    if len(arr) == 0:
        print("invalid")
    else:
        a = 3
        b = 7
        total = 0
        for i in range(len(arr)):
            if a < arr[i] and arr[i] < b:
                total += arr[i]
        print(total)

between_add([])
between_add([4, 1, 4, 8, 2, 4, 10, 1])
between_add([3,7,8])