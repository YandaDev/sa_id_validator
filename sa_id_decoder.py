from datetime import datetime  # Import datetime for date handling


def date_try_parse(date):
    """
    Try to parse a date string in DD/MM/YYYY format.
    Returns True if valid, False otherwise.
    """
    result = True
    format_str = '%d/%m/%Y'
    try:
        datetime.strptime(date, format_str)
    except:
        result = False
    return result


def has_valid_date(sa_id):
    """
    Checks if the first 6 digits of the ID form a valid date (YYMMDD).
    Tries both 1900s and 2000s centuries.
    """
    year = sa_id[0:2]
    month = sa_id[2:4]
    day = sa_id[4:6]
    date1 = f'{day}/{month}/19{year}'
    date2 = f'{day}/{month}/20{year}'
    return date_try_parse(date1) or date_try_parse(date2)


def is_valid_number_with_13_digits(sa_id):
    """
    Checks if the ID is exactly 13 digits and all numeric.
    """
    return len(sa_id) == 13 and sa_id.isdigit()


def is_odd(number):
    """
    Returns True if number is odd, False otherwise.
    """
    return number % 2 != 0


def validate_sa_id(sa_id):
    """
    Validates the SA ID number using the Luhn algorithm.
    Returns True if valid, False otherwise.
    """
    result = False
    if (
        is_valid_number_with_13_digits(sa_id)
        and
        has_valid_date(sa_id)
    ):
        total = 0
        # Luhn algorithm: process digits from right to left
        for idx, char in enumerate(reversed(sa_id)):
            digit = int(char)
            if is_odd(idx):
                digit = digit * 2
                if digit > 9:
                    sub_sum = 0
                    while digit > 0:
                        sub_sum += digit % 10
                        digit = digit // 10
                    digit = sub_sum
            total += digit
        result = total % 10 == 0
    return result


def gen_control_digit_for(sa_id):
    """
    Generates the control (check) digit for a 12-digit SA ID using the Luhn algorithm.
    """
    result = ""
    total = 0
    for idx, char in enumerate(reversed(sa_id)):
        digit = int(char)
        if not is_odd(idx):
            digit = digit * 2
            if digit > 9:
                sub_sum = 0
                while digit > 0:
                    sub_sum += digit % 10
                    digit = digit // 10
                digit = sub_sum
        total += digit
    result = (10 - total % 10) % 10
    return result


def extract_date_of_birth(sa_id):
    """
    Extracts and returns the date of birth (YYYY-MM-DD) from the first 6 digits of the ID.
    Handles century guessing based on current year.
    """
    year = int(sa_id[0:2])
    month = int(sa_id[2:4])
    day = int(sa_id[4:6])
    current_year = datetime.now().year % 100
    century = 1900 if year > current_year else 2000
    full_year = century + year
    try:
        date_of_birth = datetime(full_year, month, day)
        return date_of_birth.strftime('%Y-%m-%d')
    except ValueError:
        return None


def get_citizenship(sa_id):
    """
    Determines citizenship from the 11th digit of the ID.
    Returns 'South African Citizen', 'Permanent Resident', or 'Other/Unknown'.
    """
    if len(sa_id) < 11:
        return "Unknown"
    if sa_id[10] == '0':
        return "South African Citizen"
    elif sa_id[10] == '1':
        return "Permanent Resident"
    else:
        return "Other/Unknown"


def get_sex(sa_id):
    """
    Determines sex from digits 7-10 of a South African ID no.
    Returns 'Male', 'Female', or 'Other'.
    """
    if len(sa_id) < 10:
        return "Unknown"
    sex_digits = int(sa_id[6:10])
    if 0 <= sex_digits <= 4999:
        return "Female"
    elif 5000 <= sex_digits <= 9999:
        return "Male"
    else:
        return "Other"


if __name__ == "__main__":
    sa_id = input("Enter your 13-digit South African ID number: ").strip()
    print("\n========== SA ID Decoder ==========")
    print(f"ID Entered: {sa_id}")

    if validate_sa_id(sa_id):
        print("Validation: Valid")
        date_of_birth = extract_date_of_birth(sa_id)
        citizenship = get_citizenship(sa_id)
        # If citizenship is Other/Unknown, set sex to Unknown
        if citizenship == "Other/Unknown":
            sex = "Unknown"
        else:
            sex = get_sex(sa_id)
        print(f"Date of Birth: {date_of_birth}")
        print(f"Citizenship: {citizenship}")
        print(f"Sex: {sex}")
    else:
        print("Validation: Invalid")
        print("Invalid SA ID number. Cannot extract details.")
    print("===================================\n")
