def max_occurrences(array):
    if len(array) == 0:
        print("count_occurrences:",0)
    else:
        max_number = array[0]
        count = 1
        
        for i in range(1, len(array)):
            if array[i] > max_number:
                max_number = array[i]
                count = 1
            elif array[i] == max_number:
                count += 1
                
        print("count_occurrences:",count)

max_occurrences([3, 2, 1, 3])
max_occurrences([10, 5, 20, 8, 15])
max_occurrences([7])
max_occurrences([5, 5, 5, 5])
max_occurrences([])
max_occurrences([-10, -3, -5, -3, -20])
max_occurrences([-5, 0, -2, 0, -1])
max_occurrences([9, 2, 4, 6, 9])
max_occurrences([1, 2, 3, 4, 4])
max_occurrences([8, 8, 5, 2, 1])

