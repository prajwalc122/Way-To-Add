#write a program to demonstrate time complexity:linear and quadratic time?
def print_all_elements(arr):
    for element in arr:
        print(element)

def print_pairs(arr):
    for i in range (len(arr)):
        for j in range(len(arr)):
            print(arr[i],arr[j])

numbers=[1,3,4,5,8,9]

print("linear time example , printing all elements")
print_all_elements(numbers)

print("quadratic time example,printing pairs")
print_pairs(numbers)
