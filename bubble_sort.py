def bubble_sort_descending(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] < arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

data = [7, 8, 6, 4, 9, 3, 2, 1, 5]
hasil = bubble_sort_descending(data)
print("Bubble Sort Descending:", hasil)