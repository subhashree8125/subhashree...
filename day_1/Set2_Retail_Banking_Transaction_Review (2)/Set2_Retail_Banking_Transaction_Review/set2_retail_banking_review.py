"""Set 2 - Retail Banking Transaction Review."""

import csv
from datetime import datetime


def load_transactions(file_path):
    transactions = []
    with open(file_path, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            transactions.append({
                "id": int(row["transactionId"]),
                "account": row["accountId"],
                "amount": float(row["amount"]),
                "merchant": row["merchant"],
                "date": row["postingDate"]
            })
    return transactions


# Task 1: Binary Search and Linear Search
def binary_search(ids, target):
    low, high = 0, len(ids) - 1
    comparisons = 0

    while low <= high:
        mid = (low + high) // 2
        comparisons += 1
        if ids[mid] == target:
            return mid, comparisons
        if ids[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1, comparisons


def linear_search(ids, target):
    comparisons = 0
    for i in range(len(ids)):
        comparisons += 1
        if ids[i] == target:
            return i, comparisons
    return -1, comparisons


def run_task1(transactions):
    print("\n=== Task 1: Binary Search vs Linear Search ===")
    ids = [t["id"] for t in transactions]
    n = len(ids)

    # Best case: the first middle element is found immediately.
    _, best = binary_search(ids, ids[(n - 1) // 2])
    # Average case: calculate the average comparisons for all existing IDs.
    total_comparisons = 0
    for transaction_id in ids:
        _, count = binary_search(ids, transaction_id)
        total_comparisons += count
    average = total_comparisons / n
    # Worst case: a missing ID checks the full search path.
    _, worst = binary_search(ids, 999999)

    target = ids[50000]
    _, linear_count = linear_search(ids, target)
    _, binary_count = binary_search(ids, target)

    print(f"Transaction IDs: {n}")
    print(f"Binary Search comparisons - Best: {best}, Average: {average:.2f}, Worst: {worst}")
    print(f"Linear Search comparisons for ID {target}: {linear_count}")
    print(f"Binary Search comparisons for ID {target}: {binary_count}")
    print("Binary Search is faster because it halves the search range each step.")


# Task 2: Insertion Sort and Merge Sort
def insertion_sort(statement):
    result = statement[:]
    for i in range(1, len(result)):
        current = result[i]
        j = i - 1
        while j >= 0 and result[j]["date"] > current["date"]:
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = current
    return result


def merge_sort(statement):
    if len(statement) <= 1:
        return statement

    mid = len(statement) // 2
    left = merge_sort(statement[:mid])
    right = merge_sort(statement[mid:])
    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i]["date"] <= right[j]["date"]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result


def run_task2(transactions):
    print("\n=== Task 2: Sort Customer Statement by Posting Date ===")
    statement = [t for t in transactions if t["account"] == "ACC1001"]
    insertion_result = insertion_sort(statement)
    merge_result = merge_sort(statement)

    print(f"Customer statement records: {len(statement)}")
    print("First 5 sorted transactions (Insertion Sort):")
    for item in insertion_result[:5]:
        print(f"  {item['id']} | {item['date']} | {item['amount']:.2f}")

    print("First 5 sorted transactions (Merge Sort):")
    for item in merge_result[:5]:
        print(f"  {item['id']} | {item['date']} | {item['amount']:.2f}")

    print(f"Both sorting results match: {insertion_result == merge_result}")
    same_time = "2026-12-16 12:00:00"
    original_order = [t["id"] for t in statement if t["date"] == same_time]
    sorted_order = [t["id"] for t in insertion_result if t["date"] == same_time]
    print(f"Same-timestamp transaction IDs before sorting: {original_order}")
    print(f"Same-timestamp transaction IDs after sorting:  {sorted_order}")
    print("Stable sorting keeps transactions with equal timestamps in their original order.")


# Task 3: Duplicate Posting Detection
def find_duplicates(transactions):
    seen = {}
    duplicates = []

    for item in transactions:
        key = (item["account"], item["amount"], item["merchant"])
        current_time = datetime.strptime(item["date"], "%Y-%m-%d %H:%M:%S")

        if key in seen:
            for previous in seen[key]:
                previous_time = datetime.strptime(previous["date"], "%Y-%m-%d %H:%M:%S")
                seconds = abs((current_time - previous_time).total_seconds())
                if seconds <= 60:
                    duplicates.append((previous, item))
        else:
            seen[key] = []

        seen[key].append(item)

    return duplicates


def run_task3(transactions):
    print("\n=== Task 3: Duplicate Posting Detection ===")
    duplicates = find_duplicates(transactions)
    print(f"Duplicate pairs found: {len(duplicates)}")
    for first, second in duplicates[:5]:
        print(
            f"  {first['account']} | {first['amount']:.2f} | {first['merchant']}: "
            f"{first['id']} and {second['id']}"
        )
    print("A dictionary is suitable because it checks matching keys in O(1) average time.")


# Task 4: Queue and Stack without library collections
class Queue:
    def __init__(self):
        self.items = []

    def enqueue(self, item):
        self.items.append(item)

    def dequeue(self):
        if not self.items:
            return None
        return self.items.pop(0)


class Stack:
    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)

    def pop(self):
        if not self.items:
            return None
        return self.items.pop()


def run_task4():
    print("\n=== Task 4: Manual Review Queue and Adjustment Stack ===")
    review_queue = Queue()
    review_queue.enqueue("TRX200101")
    review_queue.enqueue("TRX200102")
    review_queue.enqueue("TRX200103")
    print(f"Next manual review (FIFO): {review_queue.dequeue()}")

    adjustments = Stack()
    adjustments.push("Adjustment 1: Fee correction")
    adjustments.push("Adjustment 2: Refund correction")
    print(f"Reverse last adjustment (LIFO): {adjustments.pop()}")


# Task 5: Divide and Conquer Min/Max vs Brute Force
def divide_min_max(values, start, end):
    if start == end:
        return values[start], values[start]
    if end == start + 1:
        return min(values[start], values[end]), max(values[start], values[end])

    mid = (start + end) // 2
    left_min, left_max = divide_min_max(values, start, mid)
    right_min, right_max = divide_min_max(values, mid + 1, end)
    return min(left_min, right_min), max(left_max, right_max)


def brute_min_max(values):
    smallest = largest = values[0]
    for value in values[1:]:
        if value < smallest:
            smallest = value
        if value > largest:
            largest = value
    return smallest, largest


def run_task5(transactions):
    print("\n=== Task 5: Highest and Lowest Transaction Amount ===")
    amounts = [item["amount"] for item in transactions]
    divide_result = divide_min_max(amounts, 0, len(amounts) - 1)
    brute_result = brute_min_max(amounts)
    print(f"Divide and Conquer - Lowest: {divide_result[0]:.2f}, Highest: {divide_result[1]:.2f}")
    print(f"Brute Force       - Lowest: {brute_result[0]:.2f}, Highest: {brute_result[1]:.2f}")
    print("Both methods give the same result. Divide and conquer splits the data into smaller parts.")


def main():
    file_path = "data/transactions.csv"
    transactions = load_transactions(file_path)

    print("RETAIL BANKING TRANSACTION REVIEW")
    print(f"Records loaded: {len(transactions)}")
    run_task1(transactions)
    run_task2(transactions)
    run_task3(transactions)
    run_task4()
    run_task5(transactions)


if __name__ == "__main__":
    main()
