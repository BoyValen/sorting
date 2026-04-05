def insertion_sort_descending(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and key > arr[j]:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr

data = [7, 8, 6, 4, 9, 3, 2, 1, 5]
hasil = insertion_sort_descending(data)
print("Insertion Sort Descending:", hasil)