def descbinary(arr,target):
    comparison = 0
    position = -1

    left = 0 
    right = len(arr) - 1
    while left <= right:
        mid_index = (left+right)//2

        comparison += 1
        if arr[mid_index] == target:
            position = mid_index
            break
        elif target < arr[mid_index]:
                left = mid_index + 1
        elif target > arr[mid_index]:
               right = mid_index - 1 

    print("position:",position)
    print("comparison:",comparison)


descbinary([70,66,60,55,53,52,30,20,10,9],53)