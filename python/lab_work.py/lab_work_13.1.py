#question-1

array=[10,20,30,40,50]


print("Array element:-")
for i in array:
    print(i)

#question-2


array = [10, 20, 30, 40, 50]

total = 0

for i in array:
    total = total + i

print("Sum of array elements:", total)

#question-3


array = [25, 10, 45, 5, 30]

maximum = max(array)
minimum = min(array)

print("Maximum value:", maximum)
print("Minimum value:", minimum)

#question-4

array = [10, 20, 30, 40, 50]

print("Original array:", array)

array.insert(2, 25)

print("Array after insertion:", array)

#question-5

array = [10, 20, 30, 40, 50]

print("Original array:", array)

array.remove(30)

print("Array after deletion:", array)


#question-6


array = [10, 20, 30, 40, 50]

print("Original array:", array)

array[2] = 100

print("Updated array:", array)


#question-7

array = [10, 20, 30, 40, 50]

search = int(input("Enter element to search: "))

if search in array:
    print("Element found at index:", array.index(search))
else:
    print("Element not found")


#question-8


array1 = [10, 20, 30]

array2 = [40, 50, 60]

array3 = array1 + array2

print("First array:", array1)
print("Second array:", array2)
print("Concatenated array:", array3)


#question-9


array = [50, 20, 40, 10, 30]

print("Original list:", array)

array.sort()

print("Sorted list:", array)




