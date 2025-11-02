
# South African ID Decoder & Batch Processor - User Guide & SOP


## Overview
This solution includes two main scripts:
1. **ID Decoder**: Decodes a single South African ID number (13 digits) and extracts key information:
   - Validity (using the Luhn algorithm)
   - Citizenship status
   - Sex (biological, as encoded in the ID)
   - Date of birth
2. **Batch Processor (`process_sa_ids.py`)**: Automates cleaning, validation, and enrichment of a CSV file containing multiple ID numbers. It:
   - Restores missing leading zeroes for IDs
   - Validates each ID
   - Extracts and fills in sex, date of birth, citizenship, and validity columns


## Logic & Decoding Steps

### Single ID Decoder
1. **Input**: The user is prompted to enter a 13-digit South African ID number.
2. **Validation**:
   - Checks if the input is exactly 13 digits and numeric.
   - Uses the Luhn algorithm to verify the check digit (last digit).
   - Checks if the date of birth segment (YYMMDD) is a valid date.
3. **Date of Birth Extraction**:
   - The first six digits (YYMMDD) are extracted.
   - The century is guessed based on the current year.
   - The date is formatted as YYYY-MM-DD.
4. **Citizenship Determination**:
   - The 11th digit: '0' = South African Citizen, '1' = Permanent Resident, other = Unknown.
5. **Sex Determination**:
   - Digits 7-10: 0000-4999 = Female, 5000-9999 = Male, other = Other/Unknown.
   - If citizenship is 'Other/Unknown', sex is also reported as 'Unknown'.
6. **Output**:
   - The program prints a formatted summary including validation status, date of birth, citizenship, and sex.

### Batch Processor (`process_sa_ids.py`)
1. **Input**: Reads a CSV file with columns for ID numbers and empty columns for sex, DOB, citizenship, and validity.
2. **Cleaning**:
   - Pads IDs with leading zeroes to ensure 13 digits.
   - Normalizes all ID numbers up-front to 13-digit zero-padded strings where possible. Non-numeric or clearly invalid IDs are left marked as invalid and are not padded.
   - Checks for plausible birth years (e.g., 2000s).
3. **Validation & Enrichment**:
   - Validates each ID using the same logic as the single decoder.
   - Extracts date of birth, citizenship, and sex for each ID.
   - If citizenship is 'Other/Unknown', sex is set to 'Unknown'.
   - Fills in the results in the appropriate columns.
4. **Output**:
   - Writes the processed results to a new file named `processed_results.csv` in the same directory. The original input CSV is left unchanged.


## How to Run the Programs

### Single ID Decoder
1. **Requirements**:
   - Python 3.x installed on your system.
   - The script file (e.g., `sa_id_decoder.py`) in your working directory.
2. **Steps**:
   - Open a terminal or command prompt.
   - Navigate to the folder containing the script.
   - Run the script:
     ```bash
     python sa_id_decoder.py
     ```
   - When prompted, enter your 13-digit South African ID number and press Enter.
   - View the decoded information in the output.

### Batch Processor (`process_sa_ids.py`)
1. **Requirements**:
   - Python 3.x and pandas installed on your system.
   - The script file (`process_sa_ids.py`) and your CSV file in your working directory.
2. **Steps**:
   - Open a terminal or command prompt.
   - Navigate to the folder containing the script and CSV file.
   - Run the script:
     ```bash
     python process_sa_ids.py
     ```
   - The script will read, clean, validate, and enrich the CSV file, filling in all columns automatically.
   - The results will be saved to a new file called `processed_results.csv` in the same directory. View this file for the processed results.





