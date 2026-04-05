def selection_sort_descending(arr):
    n = len(arr)
    for i in range(n):
        max_idx = i
        for j in range(i + 1, n):
            if arr[j] > arr[max_idx]:
                max_idx = j
        arr[i], arr[max_idx] = arr[max_idx], arr[i]
    return arr

data = [7, 8, 6, 4, 9, 3, 2, 1, 5]
hasil = selection_sort_descending(data)
print("Selection Sort Descending:", hasil)