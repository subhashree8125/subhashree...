# Set 2 – Retail Banking Transaction Review

## Project files
- `set2_retail_banking_review.py` – Python code for Tasks 1 to 5.
- `data/transactions.csv` – 100,000 transaction records.
- `output.txt` – actual console output from the latest run.
- `COMPLEXITY_ANALYSIS.txt` – best, average, worst time complexity, space and short reasons.

## How to run
1. Extract the ZIP file.
2. Open the project folder in VS Code.
3. Run this command in the terminal:

   `python set2_retail_banking_review.py`

Keep the `data` folder beside the Python file and run the command from the project folder.

## Tasks included
1. Binary Search and Linear Search on 100,000 sorted transaction IDs.
2. Insertion Sort and Merge Sort on the selected customer's full statement, including a stability demonstration.
3. Duplicate posting detection for the same account, amount and merchant within 60 seconds.
4. A manually implemented Queue for the review backlog and Stack for reversing the last adjustment.
5. Divide and conquer for highest and lowest transaction amount, compared with a brute-force scan.

The Python code uses only `csv` and `datetime` imports. It does not use `os`, `pathlib`, `random`, `time`, or library collection classes.
