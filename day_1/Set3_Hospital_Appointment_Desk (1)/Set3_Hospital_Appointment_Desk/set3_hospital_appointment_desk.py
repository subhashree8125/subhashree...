"""Set 3 - Hospital Appointment Desk."""

import csv
import time


# ------------------------------------------------------------
# Common functions: read the CSV files
# ------------------------------------------------------------

def load_patients(file_name):
    patients = []

    with open(file_name, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            patient = {
                "id": int(row["patientId"]),
                "name": row["patientName"],
                "age": int(row["age"]),
                "department": row["department"]
            }
            patients.append(patient)

    return patients


def load_appointments(file_name):
    appointments = []

    with open(file_name, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            appointment = {
                "id": row["appointmentId"],
                "patient": row["patientId"],
                "doctor": row["doctorId"],
                "department": row["department"],
                "urgency": int(row["urgency"]),
                "start": row["startTime"],
                "end": row["endTime"],
                "arrival": row["arrivalTime"]
            }
            appointments.append(appointment)

    return appointments


# ------------------------------------------------------------
# Task 1: Linear Search and Binary Search
# ------------------------------------------------------------

def linear_search(patients, target_id):
    for patient in patients:
        if patient["id"] == target_id:
            return patient

    return None


def binary_search(patients, target_id):
    low = 0
    high = len(patients) - 1

    while low <= high:
        middle = (low + high) // 2

        if patients[middle]["id"] == target_id:
            return patients[middle]

        if patients[middle]["id"] < target_id:
            low = middle + 1
        else:
            high = middle - 1

    return None


def run_task1(patients):
    print("\n=== Task 1: Linear Search vs Binary Search ===")

    targets = []

    # Prepare 1,000 patient IDs that are present in the file.
    for i in range(1000):
        position = i * 20
        targets.append(patients[position]["id"])

    start_time = time.perf_counter()

    for patient_id in targets:
        linear_search(patients, patient_id)

    linear_time = (time.perf_counter() - start_time) * 1000

    start_time = time.perf_counter()

    for patient_id in targets:
        binary_search(patients, patient_id)

    binary_time = (time.perf_counter() - start_time) * 1000

    print(f"Patient records loaded: {len(patients)}")
    print(f"Number of look-ups: {len(targets)}")
    print(f"Linear Search time: {linear_time:.3f} ms")
    print(f"Binary Search time: {binary_time:.3f} ms")

    if binary_time > 0:
        print(f"Binary Search speed difference: {linear_time / binary_time:.2f}x")

    print("Binary Search is faster because it checks the middle record")
    print("and removes half of the remaining records in each step.")


# ------------------------------------------------------------
# Task 2: Selection Sort and Quick Sort
# ------------------------------------------------------------

def appointment_key(appointment):
    return (appointment["urgency"], appointment["arrival"])


def selection_sort_appointments(appointments):
    result = appointments[:]
    swaps = 0
    n = len(result)

    for i in range(n):
        best_position = i

        for j in range(i + 1, n):
            if appointment_key(result[j]) < appointment_key(result[best_position]):
                best_position = j

        if best_position != i:
            result[i], result[best_position] = result[best_position], result[i]
            swaps += 1

    return result, swaps


def quick_sort_appointments(appointments):
    result = appointments[:]
    swap_count = [0]

    def quick_sort(low, high):
        if low < high:
            pivot_position = partition(low, high)
            quick_sort(low, pivot_position - 1)
            quick_sort(pivot_position + 1, high)

    def partition(low, high):
        pivot = appointment_key(result[high])
        smaller = low - 1

        for current in range(low, high):
            if appointment_key(result[current]) <= pivot:
                smaller += 1

                if smaller != current:
                    result[smaller], result[current] = result[current], result[smaller]
                    swap_count[0] += 1

        if smaller + 1 != high:
            result[smaller + 1], result[high] = result[high], result[smaller + 1]
            swap_count[0] += 1

        return smaller + 1

    quick_sort(0, len(result) - 1)

    return result, swap_count[0]


def run_task2(appointments):
    print("\n=== Task 2: Selection Sort vs Quick Sort ===")

    # Use the full day's appointment list.
    start_time = time.perf_counter()
    selection_result, selection_swaps = selection_sort_appointments(appointments)
    selection_time = (time.perf_counter() - start_time) * 1000

    start_time = time.perf_counter()
    quick_result, quick_swaps = quick_sort_appointments(appointments)
    quick_time = (time.perf_counter() - start_time) * 1000

    print(f"Appointments sorted: {len(appointments)}")
    print(f"Selection Sort swaps: {selection_swaps}")
    print(f"Selection Sort time: {selection_time:.3f} ms")
    print(f"Quick Sort swaps: {quick_swaps}")
    print(f"Quick Sort time: {quick_time:.3f} ms")

    print("First 5 appointments after sorting:")
    for appointment in quick_result[:5]:
        print(
            f"  {appointment['id']} | Urgency {appointment['urgency']} | "
            f"{appointment['arrival']} | {appointment['patient']}"
        )

    selection_keys = [appointment_key(item) for item in selection_result]
    quick_keys = [appointment_key(item) for item in quick_result]
    print(f"Both sorting methods follow the same urgency and arrival order: {selection_keys == quick_keys}")


# ------------------------------------------------------------
# Task 3: Detect double-booked appointments using a dictionary
# ------------------------------------------------------------

def find_double_bookings(appointments):
    seen = {}
    duplicates = []

    for appointment in appointments:
        key = (appointment["patient"], appointment["start"], appointment["end"])

        if key in seen:
            duplicates.append((seen[key], appointment))
        else:
            seen[key] = appointment

    return duplicates


def run_task3(appointments):
    print("\n=== Task 3: Double-Booking Detection ===")

    duplicates = find_double_bookings(appointments)

    print(f"Appointments checked: {len(appointments)}")
    print(f"Double-booked pairs found: {len(duplicates)}")

    for first, second in duplicates:
        print(
            f"  Patient {first['patient']} | Slot {first['start']}-{first['end']}: "
            f"{first['id']} and {second['id']}"
        )

    print("A dictionary checks a patient and slot key quickly.")
    print("A list scan would compare many records and take more time.")


# ------------------------------------------------------------
# Task 4: Queue and Stack implemented from scratch
# ------------------------------------------------------------

class Queue:
    def __init__(self):
        self.items = []

    def enqueue(self, patient_token):
        self.items.append(patient_token)

    def dequeue(self):
        if len(self.items) == 0:
            return None

        return self.items.pop(0)

    def is_empty(self):
        return len(self.items) == 0

    def size(self):
        return len(self.items)


class Stack:
    def __init__(self):
        self.items = []

    def push(self, patient):
        self.items.append(patient)

    def pop(self):
        if len(self.items) == 0:
            return None

        return self.items.pop()

    def is_empty(self):
        return len(self.items) == 0

    def size(self):
        return len(self.items)


def run_task4():
    print("\n=== Task 4: Walk-in Queue and Recent Patient Stack ===")

    walk_in_queue = Queue()

    walk_in_queue.enqueue("TOKEN101")
    walk_in_queue.enqueue("TOKEN102")
    walk_in_queue.enqueue("TOKEN103")

    print(f"Walk-in queue size: {walk_in_queue.size()}")
    print(f"Next token to call (FIFO): {walk_in_queue.dequeue()}")

    recent_patients = Stack()

    recent_patients.push("Patient 300101")
    recent_patients.push("Patient 300205")
    recent_patients.push("Patient 300310")

    print(f"Recent patient history size: {recent_patients.size()}")
    print(f"Last patient viewed (LIFO): {recent_patients.pop()}")


# ------------------------------------------------------------
# Task 5: Dynamic Programming for maximum appointments
# ------------------------------------------------------------

def time_to_minutes(clock_time):
    parts = clock_time.split(":")
    hours = int(parts[0])
    minutes = int(parts[1])

    return hours * 60 + minutes


def prepare_doctor_appointments(appointments, doctor_id):
    doctor_list = []

    for appointment in appointments:
        if appointment["doctor"] == doctor_id:
            start = time_to_minutes(appointment["start"])
            end = time_to_minutes(appointment["end"])

            doctor_list.append({
                "id": appointment["id"],
                "patient": appointment["patient"],
                "start": start,
                "end": end
            })

    doctor_list.sort(key=lambda item: item["end"])

    return doctor_list


def find_previous_appointment(appointments, current_position):
    current_start = appointments[current_position]["start"]

    for position in range(current_position - 1, -1, -1):
        if appointments[position]["end"] <= current_start:
            return position

    return -1


def maximum_appointments_dp(appointments):
    count = len(appointments)

    if count == 0:
        return 0, []

    dp = [0] * count
    selected = [[] for i in range(count)]

    dp[0] = 1
    selected[0] = [appointments[0]["id"]]

    for i in range(1, count):
        previous = find_previous_appointment(appointments, i)

        if previous == -1:
            include_count = 1
            include_list = [appointments[i]["id"]]
        else:
            include_count = dp[previous] + 1
            include_list = selected[previous] + [appointments[i]["id"]]

        exclude_count = dp[i - 1]
        exclude_list = selected[i - 1]

        if include_count > exclude_count:
            dp[i] = include_count
            selected[i] = include_list
        else:
            dp[i] = exclude_count
            selected[i] = exclude_list[:]

    return dp[count - 1], selected[count - 1]


def maximum_appointments_greedy(appointments):
    selected = []
    last_end = -1

    for appointment in appointments:
        if appointment["start"] >= last_end:
            selected.append(appointment["id"])
            last_end = appointment["end"]

    return len(selected), selected


def run_task5(appointments):
    print("\n=== Task 5: Dynamic Programming vs Greedy ===")

    doctor_appointments = prepare_doctor_appointments(appointments, "DOC001")

    dp_count, dp_list = maximum_appointments_dp(doctor_appointments)
    greedy_count, greedy_list = maximum_appointments_greedy(doctor_appointments)

    print(f"Doctor DOC001 appointments considered: {len(doctor_appointments)}")
    print(f"Dynamic Programming maximum appointments: {dp_count}")
    print(f"Greedy maximum appointments: {greedy_count}")
    print(f"DP selected appointment IDs: {dp_list}")
    print(f"Greedy selected appointment IDs: {greedy_list}")

    print("Both methods find the maximum count for this activity-selection problem.")
    print("Dynamic Programming checks include and exclude choices for each appointment.")
    print("Greedy selects the next appointment that finishes earliest.")


# ------------------------------------------------------------
# Main program
# ------------------------------------------------------------

def main():
    patients = load_patients("data/patients.csv")
    appointments = load_appointments("data/appointments.csv")

    print("HOSPITAL APPOINTMENT DESK")
    print(f"Patient records loaded: {len(patients)}")
    print(f"Appointments loaded: {len(appointments)}")

    run_task1(patients)
    run_task2(appointments)
    run_task3(appointments)
    run_task4()
    run_task5(appointments)


if __name__ == "__main__":
    main()
