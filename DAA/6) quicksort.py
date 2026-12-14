import random

# Deterministic Quick Sort
def partition(arr, low, high):

    pivot = arr[high]
    i = low - 1

    for j in range(low, high):

        if arr[j] <= pivot:
            i = i + 1
            arr[i], arr[j] = arr[j], arr[i]

    arr[i + 1], arr[high] = arr[high], arr[i + 1]

    return i + 1


def quick_sort(arr, low, high):

    if low < high:

        p = partition(arr, low, high)

        quick_sort(arr, low, p - 1)
        quick_sort(arr, p + 1, high)


# Randomized Quick Sort
def random_partition(arr, low, high):

    random_index = random.randint(low, high)

    arr[random_index], arr[high] = arr[high], arr[random_index]

    return partition(arr, low, high)


def randomized_quick_sort(arr, low, high):

    if low < high:

        p = random_partition(arr, low, high)

        randomized_quick_sort(arr, low, p - 1)
        randomized_quick_sort(arr, p + 1, high)


# Main Program
n = int(input("Enter number of elements: "))

arr = []

for i in range(n):
    x = int(input("Enter element: "))
    arr.append(x)

# Deterministic Quick Sort
a = arr.copy()

quick_sort(a, 0, n - 1)

print("Deterministic Quick Sort:", a)

# Randomized Quick Sort
b = arr.copy()

randomized_quick_sort(b, 0, n - 1)

print("Randomized Quick Sort:", b)


#VIVA QUESTIONS - 

# Q1. What is Quick Sort?
# A: Quick Sort is a sorting algorithm based on the Divide and Conquer technique. It uses a pivot to divide an array into smaller parts.

# Q2. What is a pivot?
# A: A pivot is an element selected to divide the array. Smaller elements are placed on its left and larger elements on its right.

# Q3. What is Deterministic Quick Sort?
# A: It selects the pivot using a fixed rule. For example, always choosing the last element.

# Q4. What is Randomized Quick Sort?
# A: It selects the pivot randomly from the array. This helps avoid consistently poor pivot choices.

# Q5. What is the difference between deterministic and randomized Quick Sort?
# A: Deterministic Quick Sort uses a fixed pivot selection method, whereas randomized Quick Sort selects the pivot randomly.

# Q6. What is the best-case time complexity of Quick Sort?
# A: O(n log n), when the pivot divides the array into approximately equal parts.

# Q7. What is the worst-case time complexity?
# A: O(n²), when the pivot repeatedly creates highly unbalanced partitions.

# Q8. What is the average-case time complexity?
# A: O(n log n) for both deterministic and randomized Quick Sort.

# Q9. What is Divide and Conquer?
# A: It is a technique that divides a problem into smaller subproblems. Each subproblem is solved separately and combined to get the result.

# Q10. Is Quick Sort a stable sorting algorithm?
# A: No, Quick Sort is generally not stable. Equal elements may change their original relative order.