def linear_search(arr, target):
    ""
    for index in range(len(arr)):
        if arr[index] == target:
            return index
            
    return -1

if __name__ == "__main__":
    data = [23, 45, 12, 8, 99, 56]
    target_value = 99
    
    print("Array:", data)
    print(f"Searching for: {target_value}")
    
    result = linear_search(data, target_value)
    
    if result != -1:
        print(f"Element found at index: {result}")
    else:
        print("Element not found in the array.")