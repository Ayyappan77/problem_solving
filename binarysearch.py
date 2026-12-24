def binary_search(arr,key):
    posit = -1
    comp = 0
    if arr is None or len(arr) == 0:
        posit = -1

    else:
        low = 0 
        high = len(arr) - 1
        while low <= high :
            mid = (low+high)//2
            comp +=1
            if key == arr[mid]:
                posit  = mid
                break
            elif key < arr[mid]:
                high = mid - 1
            else:
                low = mid + 1

    print("position:",posit)
    print("comparison:",comp)

binary_search(None,15)
binary_search([],15)
binary_search([10,15,20,22,24,27,30,60,90],15)
binary_search([10,15,20,22,24,27,30,60,90],60)
binary_search([10,15,20,22,24,27,30,60,90],24)
binary_search([10,15,20,22,24,27,30,60,90],70)
