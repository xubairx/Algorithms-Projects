def quick_sort(arr):
    if len(arr) <=1:
        return arr

    pivot = arr[0]
    less = []
    equal = []
    greater = []

    for x in arr:
        if x < pivot:
            less.append(x)
        elif x==pivot:
            equal.append(x)
        else:
            greater.append(x)

    
    sorted_less = quick_sort(less)
    sorted_greater = quick_sort(greater)
    sorted_arr = sorted_less + equal + sorted_greater
    return sorted_arr
    