#to find minValue in an list
my_Array = [15, 7, 23, 4, 18, 9, 2, 30]
min_Value = my_Array[0]

for i in my_Array:
    if i < min_Value:
        min_Value = i
        
print('min value:', min_Value)