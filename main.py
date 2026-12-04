import csv


def load_inventory(filename):
    with open(filename, mode="r", newline="", encoding="utf-8") as file:
        reader = csv.reader(file)
        rows = [row for row in reader if row]  

    if not rows:
        return [], []

   
    header = rows[0]
    records = rows[1:] if header[0].strip().lower() in {"id", "item_id", "part_id"} else rows
    return header, records


def bubble_sort_by_id(records):
    arr = [row.copy() for row in records]  
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j][0] > arr[j + 1][0]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr


def linear_search(items, target):
    attempts = 0
    for i, value in enumerate(items):
        attempts += 1
        if value == target:
            return i, attempts
    return -1, attempts


def binary_search(sorted_items, target):
    left = 0
    right = len(sorted_items) - 1
    attempts = 0

    while left <= right:
        mid = (left + right) // 2
        attempts += 1
        if sorted_items[mid] == target:
            return mid, attempts
        elif sorted_items[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1, attempts


def main():
    header, original_records = load_inventory("Robotics_Inventory.csv")
    if not original_records:
        print("Inventory is empty.")
        return
    print("Welcome to the Robotics Inventory Search Program")
    print("*" * 36)
    
    print("Search result")
    while True:
        target = input("Enter the target ID (or 'exit' to quit): ").strip()
        if target.lower() == "exit":
            break

        choice = input("lin or bin? ").strip().lower()
        print("*" * 36)
        print("Search result")

        if choice == "lin":
            idx, attempts = linear_search([row[0] for row in original_records], target)
            if idx != -1:
                print(f"Target found at index {idx} (unsorted) with {attempts} attempts")
                print(original_records[idx])
            else:
                print(f"Target not found with {attempts} attempts")

        elif choice == "bin":
            sorted_records = bubble_sort_by_id(original_records)
            sorted_ids = [row[0] for row in sorted_records]
            idx, attempts = binary_search(sorted_ids, target)
            if idx != -1:
                print(f"Target found at index {idx} (sorted) with {attempts} attempts")
                print(sorted_records[idx])
            else:
                print(f"Target not found with {attempts} attempts")

        else:
            print("Invalid choice. Enter 'lin' or 'bin'.")

        print("*" * 36)


if __name__ == "__main__":
    main()