def linear_search(account_list, target_id):
    for i in range(len(account_list)):
        if account_list[i] == target_id:
            return i
    return -1

def binary_search(account_list, target_id):
    left, right = 0, len(account_list) - 1
    while left <= right:
        mid = (left + right) // 2
        if account_list[mid] == target_id:
            return mid
        elif account_list[mid] < target_id:
            left = mid + 1
        else:
            right = mid - 1
    return -1

account_ids = [101, 203, 305, 407, 509, 610, 712]
customer_id_to_search = 407

linear_result = linear_search(account_ids, customer_id_to_search)
if linear_result != -1:
    print(f"Linear Search: Account ID {customer_id_to_search} found at index {linear_result}")
else:
    print(f"Linear Search: Account ID {customer_id_to_search} not found.")

binary_result = binary_search(account_ids, customer_id_to_search)
if binary_result != -1:
    print(f"Binary Search: Account ID {customer_id_to_search} found at index {binary_result}")
else:
    print(f"Binary Search: Account ID {customer_id_to_search} not found.")
