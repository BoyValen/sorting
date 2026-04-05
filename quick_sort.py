def quick_sort_descending(arr):
    if len(arr) <= 1:
        return arr
    
    pivot = arr[-1]
    
    left = [x for x in arr[:-1] if x >= pivot]
    right = [x for x in arr[:-1] if x < pivot]
    
    return quick_sort_descending(left) + [pivot] + quick_sort_descending(right)

data = [7, 8, 6, 4, 9, 5, 2, 1, 3]
hasil = quick_sort_descending(data)
print("Quick Sort Descending:", hasil)