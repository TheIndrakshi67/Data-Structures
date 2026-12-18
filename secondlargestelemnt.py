def print2largest(a,a_size):
    largest=secondLargest=-2147483648
    for i in range(a_size):
        if (a[i]>largest):
            secondLargest=largestlargest=a[i]
        elif (a[i]>secondLargest and a[i] != largest):
            secondLargest=a[i]
    print(secondLargest)