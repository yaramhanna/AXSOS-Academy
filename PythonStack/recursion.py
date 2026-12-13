
#Recursive Binary Search

def binarySearch (arr, value):
    if len(arr) == 0:
        return False

    mid = len(arr) // 2

    if arr[mid] == value:
        return True

    elif value < arr[mid]:
        return binarySearch(arr[:mid], value)

    else:
        return binarySearch(arr[mid + 1:], value)

print(binarySearch([1, 3, 5, 6], 4))       
print(binarySearch([4, 5, 6, 8, 12], 5))   


#Greatest Common Factor
#Pt1
def gCF(num1, num2):
    if num1 == 0:
        return num2

    if num2 == 0:
        return num1

    if num1 == num2:
        return num1

    elif num1 > num2:
        return gCF(num1 - num2, num2)

    else:
        return gCF(num1, num2 - num1)


print(gCF(12, 18))  
print(gCF(20, 30))  
print(gCF(8, 12))   

#Pt2
def rGCF(num1, num2):
    if num1 == 0:
        return num2

    if num2 == 0:
        return num1

    if num1 == num2:
        return num1

    elif num1 > num2:
        return rGCF(num1 % num2, num2)

    else:
        return rGCF(num1, num2 % num1)


print(rGCF(12, 18))          
print(rGCF(20, 30))          
print(rGCF(123456, 987654))   

