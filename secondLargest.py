

arr = [15, 7, 23, 4, 18, 9, 2, 30]

largest = second_largest = float('-inf')
smallest = second_smallest = float('inf')

# second largest number  in an array
for i in arr:
    if i > largest:
        second_largest = largest
        largest = i
    elif i > second_largest and i != largest:
        second_largest = i
        
    #second smallest number in an array
    
    if i < smallest:
        second_smallest = smallest
        smallest = i
    elif i < second_smallest and i != smallest:
        second_smallest = i
        
print('second_largest:', second_largest)
print('second_smallest:', second_smallest)