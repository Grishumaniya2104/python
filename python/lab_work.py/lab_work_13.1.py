#question-1

array=[10,20,30,40,50]


print("Array element:-")
for i in array:
    print(i)

#question-2


arr = [10, 20, 30, 40, 50]

total = 0

for i in arr:
    total = total + i

print("Sum of array elements:", total)

#question-3


arr = [25, 10, 45, 5, 30]

maximum = max(arr)
minimum = min(arr)

print("Maximum value:", maximum)
print("Minimum value:", minimum)

#question-4

arr = [10, 20, 30, 40, 50]

print("Original array:", arr)

arr.insert(2, 25)

print("Array after insertion:", arr)

#question-5

arr = [10, 20, 30, 40, 50]

print("Original array:", arr)

arr.remove(30)

print("Array after deletion:", arr)


#question-6


arr = [10, 20, 30, 40, 50]

print("Original array:", arr)

arr[2] = 100

print("Updated array:", arr)


#question-7

arr = [10, 20, 30, 40, 50]

search = int(input("Enter element to search: "))

if search in arr:
    print("Element found at index:", arr.index(search))
else:
    print("Element not found")


#question-8


arr1 = [10, 20, 30]

arr2 = [40, 50, 60]

arr3 = arr1 + arr2

print("First array:", arr1)
print("Second array:", arr2)
print("Concatenated array:", arr3)


#question-9


arr = [50, 20, 40, 10, 30]

print("Original list:", arr)

arr.sort()

print("Sorted list:", arr)




