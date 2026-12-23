
# SORTING ALGORITHMS TOOLKIT

def bubble_sort(a):
    n = len(a)

    for i in range(n):
        for j in range(n - i - 1):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]

    return a


def selection_sort(a):
    n = len(a)

    for i in range(n):
        min_pos = i

        for j in range(i + 1, n):
            if a[j] < a[min_pos]:
                min_pos = j

        a[i], a[min_pos] = a[min_pos], a[i]

    return a


def insertion_sort(a):
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1

        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1

        a[j + 1] = key

    return a


def merge_sort(a):
    if len(a) <= 1:
        return a

    mid = len(a) // 2

    left = merge_sort(a[:mid])
    right = merge_sort(a[mid:])

    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


def quick_sort(a):
    if len(a) <= 1:
        return a

    pivot = a[-1]

    left = [x for x in a[:-1] if x <= pivot]
    right = [x for x in a[:-1] if x > pivot]

    return quick_sort(left) + [pivot] + quick_sort(right)


# MAIN MENU

while True:

    print("\n===== SORTING ALGORITHMS TOOLKIT =====")
    print("1. Bubble Sort")
    print("2. Selection Sort")
    print("3. Insertion Sort")
    print("4. Merge Sort")
    print("5. Quick Sort")
    print("6. Exit")

    ch = input("\nEnter your choice: ")

    if ch == "6":
        print("Thank you for using Sorting Toolkit!")
        break

    elif ch in ["1", "2", "3", "4", "5"]:

        try:
            a = list(map(int, input("Enter numbers separated by spaces: ").split()))

            if not a:
                print("Please enter at least one number.")
                continue

        except ValueError:
            print("Please enter valid integers only.")
            continue

        print("\nOriginal List:", a)

        if ch == "1":
            result = bubble_sort(a.copy())
            print("Algorithm: Bubble Sort")

        elif ch == "2":
            result = selection_sort(a.copy())
            print("Algorithm: Selection Sort")

        elif ch == "3":
            result = insertion_sort(a.copy())
            print("Algorithm: Insertion Sort")

        elif ch == "4":
            result = merge_sort(a.copy())
            print("Algorithm: Merge Sort")

        elif ch == "5":
            result = quick_sort(a.copy())
            print("Algorithm: Quick Sort")

        print("Sorted List:", result)

    else:
        print("Invalid choice! Try again.")
