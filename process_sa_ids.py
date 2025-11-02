import pandas as pd
from sa_id_decoder import validate_sa_id, extract_date_of_birth, get_citizenship, get_sex


# Path to CSV file
csv_path = "Siyanda Nhlebela - Test data - ID Numbers - Sheet1.csv"
# Output CSV file for processed results
output_csv_path = "processed_results.csv"

def clean_id(id_str):
    """
    Cleans the ID by prepending zeroes if less than 13 digits and ensures numeric.
    Returns cleaned ID or None if not fixable.
    """
    if pd.isna(id_str):
        return None
    id_str = str(id_str).strip()
    if not id_str.isdigit():
        return None
    # Pad to 13 digits
    padded = id_str.zfill(13)
    # Check plausible birth year (first two digits)
    birth_year = padded[:2]
    try:
        birth_year_int = int(birth_year)
    except ValueError:
        return padded
    # Accept 00-99, but flag if 00-25 (2000s) and original was missing leading zeros
    # If original was <13 digits and birth_year_int in 0-25, assume 2000s
    if len(id_str) < 13 and 0 <= birth_year_int <= 25:
        return padded
    return padded


# Read CSV
df = pd.read_csv(csv_path)
for col in ['ID_number', 'Validity', 'Sex', 'DOB', 'Citizenship_Status']:
    if col in df.columns:
        df[col] = df[col].astype('object')
    else:
        # If column doesn't exist, create it as object dtype
        df[col] = None
        df[col] = df[col].astype('object')

for idx, row in df.iterrows():
    raw_id = row['ID_number']
    cleaned_id = clean_id(raw_id)
    df.at[idx, 'ID_number'] = cleaned_id if cleaned_id else raw_id
    if cleaned_id:
        valid = validate_sa_id(cleaned_id)
        citizenship = get_citizenship(cleaned_id)
        # If citizenship is Other/Unknown, set gender to Unknown
        if citizenship == 'Other/Unknown':
            sex = 'Unknown'
        else:
            sex = get_sex(cleaned_id)
        df.at[idx, 'Validity'] = valid
        df.at[idx, 'Sex'] = sex
        df.at[idx, 'DOB'] = extract_date_of_birth(cleaned_id)
        df.at[idx, 'Citizenship_Status'] = citizenship
    else:
        df.at[idx, 'Validity'] = False
        df.at[idx, 'Sex'] = 'Unknown'
        df.at[idx, 'DOB'] = None
        df.at[idx, 'Citizenship_Status'] = 'Unknown'

# Write processed results to a new CSV file
df.to_csv(output_csv_path, index=False)
print(f"Data cleaning and enrichment complete. Results written to {output_csv_path}.")
