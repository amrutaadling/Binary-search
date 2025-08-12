def binary_search(num,key):
    low = 0
    high = len(num)-1
    
    while low<=high:
        mid = low + (high-low)//2

        if num[mid] == key:
            return mid      
        elif (num[mid] < key):
            low = mid + 1
        else:
            high = mid-1 

    return 0

num = [1,2,4,3,6,8]
print(binary_search(num,8))