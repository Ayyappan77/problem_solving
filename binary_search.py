from binarysearch import binary_search
target = int(input())
def Binarysearch(arr,target):
    low = 0
    high = len(arr) - 1
    res = -1
    compare = 0
    

    while low <= high:
        mid = (low + high) // 2
        compare += 1  
        
        if arr[mid] == target:
            res  = mid
            break
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    print("comparisons:",compare)
    print("position:",res)

Binarysearch([10,15,28,29,30,31,34,39,41,50,90,99,100],target)
binary_search([10,15,28,29,30,31,34,39,41,50,90,99,100],target)