# mod13_kgwm26
def validate_symbol(symbol):
    # 1-7 alphabetic characters, all uppercase
    if len(symbol) < 1 or len(symbol) > 7:
        return False
    if not symbol.isalpha():
        return False
    if symbol != symbol.upper():
        return False
    return True


def validate_chart_type(value):
    # must be 1 or 2
    return value in ("1", "2")


def validate_time_series(value):
    # must be 1,2,3, or 4
    return value in ("1", "2", "3", "4")


def validate_date(date_str):
    # YYYY-MM-DD
    if len(date_str) != 10:
        return False
    if date_str[4] != "-" or date_str[7] != "-":
        return False

    year = date_str[0:4]
    month = date_str[5:7]
    day = date_str[8:10]

    if not (year.isdigit() and month.isdigit() and day.isdigit()):
        return False

    year = int(year)
    month = int(month)
    day = int(day)

    if month < 1 or month > 12:
        return False
    if day < 1 or day > 31:
        return False

    return True

def run_test(name, result):
    if result:
        print(name + " : PASS")
    else:
        print(name + " : FAIL")


def test_validate_symbol():
    print("\nTesting validate_symbol...")
    run_test("valid AAPL", validate_symbol("AAPL") == True)
    run_test("valid GOOG", validate_symbol("GOOG") == True)
    run_test("too long", validate_symbol("ABCDEFGH") == False)
    run_test("lowercase", validate_symbol("aapl") == False)
    run_test("numbers not allowed", validate_symbol("AAPL1") == False)

def test_validate_chart_type():
    print("\nTesting validate_chart_type...")
    run_test("valid 1", validate_chart_type("1") == True)
    run_test("valid 2", validate_chart_type("2") == True)
    run_test("invalid 3", validate_chart_type("3") == False)

def test_validate_time_series():
    print("\nTesting validate_time_series...")
    run_test("valid 1", validate_time_series("1") == True)
    run_test("valid 4", validate_time_series("4") == True)
    run_test("invalid 5", validate_time_series("5") == False)

def test_validate_date():
    print("\nTesting validate_date...")
    run_test("valid date", validate_date("2024-10-05") == True)
    run_test("bad format", validate_date("2024/10/05") == False)
    run_test("bad month", validate_date("2024-13-10") == False)
    run_test("bad day", validate_date("2024-10-40") == False)
    run_test("wrong length", validate_date("2024-1-1") == False)


def run_all_tests():
    test_validate_symbol()
    test_validate_chart_type()
    test_validate_time_series()
    test_validate_date()
    
if __name__ == "__main__":
    run_all_tests()