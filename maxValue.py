# max value in a list

my_array = [15, 7, 23, 4, 18, 9, 2, 30]
max_Value = my_array[0]

for i in my_array:
    if i > max_Value:
        max_Value = i
        
print('max value:', max_Value)