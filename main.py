import csv 

with open("Robotics_Inventory.csv", "r") as file:
    reader = csv.reader(file)
    data = list(reader)

def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr

def linear_search(arr, target):
    attemps = 0
    for i, value in enumerate(arr):
        attemps += 1
        if value == target:
            return i, attemps
    return -1, attemps
def binary_search(arr, target):
    left = 0
    right = len(arr) - 1
    attempts = 0
    while left <= right:
        mid = (left + right) // 2
        attempts += 1
        if arr[mid] == target:
            return mid, attempts
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1, attempts
    
def main():
    
    target = input("Enter the target ID: ")
    print("*" * 36)
    dater = bubble_sort(data)
    print("Sorted data:", dater)
    print(linear_search(dater, target))
    print(binary_search(dater, target))
    print(linear_search(dater, target))

if __name__ == "__main__":
    main()