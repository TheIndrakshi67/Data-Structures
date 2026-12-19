arr = [6, 5, 4, 3, 2, 1]
arr_size = len(arr)
print("Original array:", arr)

def reverseArray(arr, arr_size):
    for i in range(arr_size // 2):
        j = arr_size - 1 - i
        temp = arr[i]
        arr[i] = arr[j]
        arr[j] = temp

reverseArray(arr, arr_size)
print("Reversed array:", arr)

def isPalindrome(arr, arr_size):
    for i in range(arr_size // 2):
        if arr[i] != arr[arr_size - 1 - i]:
            return False
    return True

print("Is [1, 2, 3, 2, 1] a palindrome?", isPalindrome([1, 2, 3, 2, 1], 5))
print("Is [1, 2, 3] a palindrome?", isPalindrome([1, 2, 3], 3))
