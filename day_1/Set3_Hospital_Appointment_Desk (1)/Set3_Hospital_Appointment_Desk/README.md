# Set 3 – Hospital Appointment Desk

## Project files
- `set3_hospital_appointment_desk.py` – Python code for Tasks 1 to 5.
- `data/patients.csv` – 20,000 patient records sorted by patient ID.
- `data/appointments.csv` – the day's appointment roster, including a test double-booking.
- `output.txt` – actual console output from the latest successful run.
- `COMPLEXITY_ANALYSIS.txt` – best, average, worst time complexity, space and reasons.
- `SORTING_TRACE.txt` – typed Selection Sort trace for the deliverable.

## How to run
1. Extract the ZIP file.
2. Open the project folder in VS Code.
3. Open the terminal in the project folder.
4. Run:

   `python set3_hospital_appointment_desk.py`

Keep the `data` folder beside the Python file.

## Tasks included
1. Linear Search and Binary Search on 20,000 patient IDs, with 1,000 look-ups timed.
2. Selection Sort and Quick Sort by urgency and then arrival time, comparing swaps and running time.
3. Dictionary-based detection of the same patient booked in the same time slot.
4. A Queue for walk-in tokens and a Stack for recent patients, both implemented in the project.
5. Dynamic Programming to find the maximum number of non-overlapping appointments for DOC001, compared with a greedy method.

## Imports
The program uses only `csv` and `time`. It does not use `os`, `pathlib`, or library collection classes.
