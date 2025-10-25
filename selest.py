def selsction_sort(arr):
    n=len(arr)
    for i in range(n):
        min_index=i
        for j in range(i+1,n):
            if arr[j]<arr[min_index]:
                min_index=j
        arr[i],arr[min_index]=arr[min_index],arr[i]
    return arr
numbers =[60,10,40,5,20]
sorted_numbers=selsction_sort(numbers)
print("Sorted Array:",sorted_numbers)

