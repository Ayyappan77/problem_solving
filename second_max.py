def secondmax(numbers):
    first_max = float("-inf")
    second_max = float("-inf")

    for i in range(len(numbers)):
        if first_max < numbers[i]:
            first_max = numbers[i]
    for i in range(len(numbers)):
        if  second_max < numbers[i] and first_max != numbers[i]:
            second_max = numbers[i]
    print(second_max)






secondmax([10, 5, 20, 8, 15])
secondmax([1, 2, 3, 4, 5])
secondmax([50, 40, 30, 20, 10])

