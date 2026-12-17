import csv
import time
from datetime import datetime
from collections import deque


def load_orders(file_name):
    orders = []
    with open(file_name, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            row["orderId"] = int(row["orderId"])
            row["amount"] = float(row["amount"])
            orders.append(row)
    return orders


# Task 1: Searching
def linear_search(orders, target_id):
    for order in orders:
        if order["orderId"] == target_id:
            return order
    return None


def binary_search(orders, target_id):
    low = 0
    high = len(orders) - 1

    while low <= high:
        middle = (low + high) // 2
        if orders[middle]["orderId"] == target_id:
            return orders[middle]
        elif orders[middle]["orderId"] < target_id:
            low = middle + 1
        else:
            high = middle - 1
    return None


def task1_searching(orders):
    print("\n=== Task 1: Linear Search vs Binary Search ===")
    print("Orders loaded:", len(orders))

    # Search for the last ID so the linear search checks all 50,000 records.
    target_id = orders[-1]["orderId"]

    start_time = time.perf_counter()
    linear_result = linear_search(orders, target_id)
    linear_time = time.perf_counter() - start_time

    start_time = time.perf_counter()
    binary_result = binary_search(orders, target_id)
    binary_time = time.perf_counter() - start_time

    print("Target order ID:", target_id)
    print("Linear Search found order:", linear_result is not None)
    print("Linear Search time: {:.6f} seconds".format(linear_time))
    print("Binary Search found order:", binary_result is not None)
    print("Binary Search time: {:.6f} seconds".format(binary_time))
    if binary_time > 0:
        print("Binary Search speed difference: {:.2f}x".format(linear_time / binary_time))
    print("Linear Search checks records one by one.")
    print("Binary Search repeatedly halves the sorted search range.")


# Task 2: Sorting
def selection_sort(orders):
    sorted_orders = orders.copy()
    comparisons = 0
    swaps = 0

    for i in range(len(sorted_orders) - 1):
        highest_index = i
        for j in range(i + 1, len(sorted_orders)):
            comparisons += 1
            if sorted_orders[j]["amount"] > sorted_orders[highest_index]["amount"]:
                highest_index = j
        if highest_index != i:
            sorted_orders[i], sorted_orders[highest_index] = sorted_orders[highest_index], sorted_orders[i]
            swaps += 1
    return sorted_orders, comparisons, swaps


def merge_sort(orders):
    if len(orders) <= 1:
        return orders.copy()

    middle = len(orders) // 2
    left = merge_sort(orders[:middle])
    right = merge_sort(orders[middle:])

    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if left[i]["amount"] >= right[j]["amount"]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    while i < len(left):
        result.append(left[i])
        i += 1

    while j < len(right):
        result.append(right[j])
        j += 1

    return result


def task2_sorting(orders):
    print("\n=== Task 2: Sorting Orders by Amount (Descending) ===")
    # The assignment asks for sorting comparison on 10,000 records.
    sorting_orders = orders[:10000]
    print("Records used for sorting:", len(sorting_orders))

    start_time = time.perf_counter()
    selection_result, comparisons, swaps = selection_sort(sorting_orders)
    selection_time = time.perf_counter() - start_time

    start_time = time.perf_counter()
    merge_result = merge_sort(sorting_orders)
    merge_time = time.perf_counter() - start_time

    start_time = time.perf_counter()
    built_in_result = sorted(sorting_orders, key=lambda order: order["amount"], reverse=True)
    built_in_time = time.perf_counter() - start_time

    print("Selection Sort time: {:.6f} seconds".format(selection_time))
    print("Selection Sort comparisons:", comparisons)
    print("Selection Sort swaps:", swaps)
    print("Merge Sort time: {:.6f} seconds".format(merge_time))
    print("Built-in sort time: {:.6f} seconds".format(built_in_time))
    print("Selection Sort correctly sorted:", all(selection_result[i]["amount"] >= selection_result[i + 1]["amount"] for i in range(len(selection_result) - 1)))
    print("Merge Sort correctly sorted:", all(merge_result[i]["amount"] >= merge_result[i + 1]["amount"] for i in range(len(merge_result) - 1)))
    print("Built-in sort correctly sorted:", all(built_in_result[i]["amount"] >= built_in_result[i + 1]["amount"] for i in range(len(built_in_result) - 1)))
    print("First 5 orders by amount (built-in sort):")
    for order in built_in_result[:5]:
        print("  Order {} | Amount {:.2f}".format(order["orderId"], order["amount"]))


# Task 3: Duplicate detection using a dictionary
def task3_duplicates(orders):
    print("\n=== Task 3: Duplicate Order Detection ===")
    seen_orders = {}
    duplicate_pairs = []

    for order in orders:
        minute = order["createdAt"][:16]
        key = (order["customerId"], order["amount"], minute)

        if key in seen_orders:
            duplicate_pairs.append((seen_orders[key], order))
        else:
            seen_orders[key] = order

    print("Orders checked:", len(orders))
    print("Duplicate pairs found:", len(duplicate_pairs))
    for first, second in duplicate_pairs:
        print("  Customer {} | Amount {:.2f} | Minute {} | Orders {} and {}".format(
            first["customerId"], first["amount"], first["createdAt"][:16],
            first["orderId"], second["orderId"]))
    print("A dictionary stores each customer, amount and minute as a key.")
    print("Average lookup is O(1), so all records can be checked in O(n) time.")


# Task 4: Own Stack and Queue, then built-in equivalents
class OrderStack:
    def __init__(self):
        self.items = []

    def push(self, order):
        self.items.append(order)

    def pop(self):
        if len(self.items) == 0:
            return None
        return self.items.pop()

    def size(self):
        return len(self.items)


class DispatchQueue:
    def __init__(self):
        self.items = []

    def enqueue(self, order):
        self.items.append(order)

    def dequeue(self):
        if len(self.items) == 0:
            return None
        return self.items.pop(0)

    def size(self):
        return len(self.items)


def task4_stack_queue(orders):
    print("\n=== Task 4: Stack and Queue ===")
    first_orders = orders[:3]

    # Own Stack for undoing the last edit.
    own_stack = OrderStack()
    for order in first_orders:
        own_stack.push(order)
    own_undo = own_stack.pop()

    # Built-in list used as a stack.
    built_in_stack = []
    for order in first_orders:
        built_in_stack.append(order)
    built_in_undo = built_in_stack.pop()

    # Own Queue for dispatch.
    own_queue = DispatchQueue()
    for order in first_orders:
        own_queue.enqueue(order)
    own_next = own_queue.dequeue()

    # Built-in deque used as a queue.
    built_in_queue = deque()
    for order in first_orders:
        built_in_queue.append(order)
    built_in_next = built_in_queue.popleft()

    print("Own Stack last edited order (undo):", own_undo["orderId"])
    print("Built-in list Stack last edited order (undo):", built_in_undo["orderId"])
    print("Own Queue next dispatch order:", own_next["orderId"])
    print("Built-in deque Queue next dispatch order:", built_in_next["orderId"])
    print("Stack follows LIFO: the last item added is removed first.")
    print("Queue follows FIFO: the first item added is removed first.")


# Task 5: Greedy and Dynamic Programming for refund notes/coins
def greedy_change(amount, denominations):
    remaining = amount
    used = []

    for note in denominations:
        while remaining >= note:
            used.append(note)
            remaining -= note

    return used


def dp_change(amount, denominations):
    # dp[value] stores the minimum number of coins needed for that value.
    dp = [amount + 1] * (amount + 1)
    previous_coin = [0] * (amount + 1)
    dp[0] = 0

    for value in range(1, amount + 1):
        for coin in denominations:
            if coin <= value and dp[value - coin] + 1 < dp[value]:
                dp[value] = dp[value - coin] + 1
                previous_coin[value] = coin

    used = []
    value = amount
    while value > 0 and previous_coin[value] != 0:
        coin = previous_coin[value]
        used.append(coin)
        value -= coin

    return used


def task5_refund():
    print("\n=== Task 5: Greedy vs Dynamic Programming ===")
    amount = 93
    denominations = [50, 20, 10, 5, 2, 1]

    greedy_result = greedy_change(amount, denominations)
    dp_result = dp_change(amount, denominations)

    print("Refund amount:", amount)
    print("Denominations:", denominations)
    print("Greedy notes/coins:", greedy_result)
    print("Greedy minimum count:", len(greedy_result))
    print("DP notes/coins:", dp_result)
    print("DP minimum count:", len(dp_result))

    # Example where greedy does not give the minimum answer.
    fail_denominations = [4, 3, 1]
    fail_amount = 6
    fail_greedy = greedy_change(fail_amount, fail_denominations)
    fail_dp = dp_change(fail_amount, fail_denominations)
    print("Greedy failure example: amount 6, denominations [4, 3, 1]")
    print("Greedy result:", fail_greedy, "| Number used:", len(fail_greedy))
    print("DP result:", fail_dp, "| Minimum number used:", len(fail_dp))


def main():
    orders = load_orders("data/orders.csv")
    print("RETAIL ORDER DESK")
    print("Total order records loaded:", len(orders))

    task1_searching(orders)
    task2_sorting(orders)
    task3_duplicates(orders)
    task4_stack_queue(orders)
    task5_refund()


if __name__ == "__main__":
    main()
