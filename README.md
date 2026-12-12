![Data Cleaning & Excel Export Pipeline](./backend-api-banner.jpeg)
# Phone Data Cleaning & Excel Export Tool (`clean_data.py`)

An automated data-cleaning utility built with **Python**, **pandas**, and **openpyxl** to normalize raw phone records, filter invalid entries, remove duplicates, and export structured results to **CSV** and formatted **Excel (`.xlsx`)** files.

---

## Key Features

- **Phone Number Normalization:** Strips extra spaces, punctuation, and country prefixes (`+20` / `0020` / leading `20` on long strings) to standardize numbers into clean digits.
- **Format & Length Validation:** Filters out malformed or invalid entries (such as non-numeric strings or improper lengths) before final export.
- **Deduplication:** Removes duplicate phone numbers while preserving unique records and assigning a clean sequential `id`.
- **Dual Export (`CSV` & `Excel`):** Generates both a UTF-8 CSV file (`cleaned_output.csv`) and a multi-sheet Excel workbook (`cleaned_report.xlsx` containing `Cleaned Data` and `Summary` sheets).
- **Execution Summary Metrics:** Returns and prints exact counts for raw rows, valid-format rows, unique records, and removed rows.

---

## Project Structure

```text
data_cleaner_project/
├── clean_data.py          # Main data cleaning, deduplication, and export script
├── sample_raw_data.csv    # Sample raw input dataset with messy and duplicate records
├── cleaned_output.csv     # Deduplicated and normalized output in CSV format
├── cleaned_report.xlsx    # Formatted Excel workbook (Cleaned Data & Summary sheets)
└── README.md              # Project documentation
```

---

## Requirements

- **Python 3.10+**
- `pandas`
- `openpyxl`

Install dependencies using:

```bash
pip install pandas openpyxl
```

---

## How to Run

1. Open a terminal inside the project directory:
   ```bash
   cd data_cleaner_project
   ```
2. Run the cleaning script:
   ```bash
   python clean_data.py
   ```

### Sample Terminal Output

```text
Cleaning completed: {'raw_count': 8, 'valid_count': 7, 'unique_count': 4, 'removed_count': 4}
```

- `raw_count`: Total raw records read from the input CSV (`8`).
- `valid_count`: Records passing initial format/length checks (`7`).
- `unique_count`: Final unique, cleaned records exported (`4`).
- `removed_count`: Total records excluded due to invalid format or duplication (`4`).

---

## Customization & Extensibility

- **Input/Output Paths:** Adjust the file paths passed to `clean_phone_dataset(input_csv, output_csv, output_xlsx)` inside `clean_data.py` to process larger datasets or custom column names.
- **Validation Rules:** Update `normalize_phone()` to adapt country code handling, digit length rules, or additional domain-specific cleaning steps.

---

## Author

**Basem ElSokary** — Backend Developer & Information Systems Specialist  
GitHub: [github.com/Basem-ELSokary](https://github.com/Basem-ELSokary)
Portfolio: https://basem-elsokary.github.io
Basem ELSokary
