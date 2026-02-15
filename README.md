# Data Validation Testing Suite

## Project Remit

This project validates the integrity and consistency of payroll data between GTN and Payrun Excel files. It checks file formats, data structure, employee records, pay element mappings, and data types to ensure data quality before processing.

## Test Descriptions

### Test 1: File Type Validation
Validates that the GTN file is an Excel file (.xlsx or .xls). Fails when the file has an incorrect extension.

### Test 2: Empty Lines Check
Checks if the GTN file contains empty rows. Fails when empty rows are detected.

### Test 3: Header Structure Validation
Ensures the GTN file has a single header row. Fails when multiple header rows are detected.

### Test 4: Employees Present in Payrun
Verifies that all employees in the Payrun file exist in the GTN file. Fails when an employee ID is found in Payrun but missing in GTN.

### Test 5: Employees Present in GTN
Verifies that all employees in the GTN file exist in the Payrun file. Fails when an employee ID is found in GTN but missing in Payrun.

### Test 6: GTN Pay Element Mapping
Validates that all GTN pay elements have corresponding mappings in the Payrun file. Fails when a mapped Payrun column doesn't exist.

### Test 7: Payrun Pay Element Mapping
Validates that all Payrun pay elements have mappings defined. Fails when a Payrun column has no mapping in the configuration.

### Test 8: Numeric Value Validation
Ensures all pay element values in the GTN file are numeric. Fails when non-numeric values (text) are detected.

### Test 9: All Valid Data
Comprehensive test using correctly formatted data. All validations should pass.

## Running Tests

Run all tests:
```bash
python -m unittest tests.test_validation
```

Run individual test:
```bash
python -m unittest tests.test_validation.TestDataValidation.test_01_invalid_file_type
python -m unittest tests.test_validation.TestDataValidation.test_02_line_breaks
python -m unittest tests.test_validation.TestDataValidation.test_03_header_change
python -m unittest tests.test_validation.TestDataValidation.test_04_employees_are_present_payrun
python -m unittest tests.test_validation.TestDataValidation.test_05_employees_are_present_gtn
python -m unittest tests.test_validation.TestDataValidation.test_06_gtn_missing_mapping
python -m unittest tests.test_validation.TestDataValidation.test_07_payrun_missing_mapping
python -m unittest tests.test_validation.TestDataValidation.test_08_valid_values
python -m unittest tests.test_validation.TestDataValidation.test_all_valid
```

## Dependencies

- pandas
- openpyxl
- unittest (built-in)

Install dependencies:
```bash
pip install -r requirements.txt
```