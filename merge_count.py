def merge_count(a, left, mid, right):
    n1 = mid - left + 1
    n2 = right - mid
    L = a[left:mid+1]
    R = a[mid+1:right+1]
    i = j = 0
    k = left
    inv = 0
    while i < n1 and j < n2:
        if L[i] <= R[j]:
            a[k] = L[i]
            i += 1
        else:
            a[k] = R[j]
            j += 1
            inv += n1 - i
        k += 1
    while i < n1:
        a[k] = L[i]
        i += 1
        k += 1
    while j < n2:
        a[k] = R[j]
        j += 1
        k += 1
    return inv

def merge_sort_count(a, left, right):
    inv = 0
    if left < right:
        mid = (left + right) // 2
        inv += merge_sort_count(a, left, mid)
        inv += merge_sort_count(a, mid+1, right)
        inv += merge_count(a, left, mid, right)
    return inv

def main():
    arr = [8, 4, 2, 1, 3, 7, 6, 5]
    print("Original", arr)
    inv = merge_sort_count(arr, 0, len(arr)-1)
    print("Sorted", arr)
    print("Inversions:", inv)

if __name__ == "__main__":
    main()
