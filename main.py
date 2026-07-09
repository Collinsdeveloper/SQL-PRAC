import sqlite3


def get_connection():
    """
    Connect to the SQLite database.
    """
    return sqlite3.connect("data.sqlite")


def basic_select():
    """
    Select all employees.
    """
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM employees;
    """)

    rows = cursor.fetchall()
    conn.close()
    return rows


def select_filter():
    """
    Return only employees from the USA.
    """
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM employees
        WHERE country = 'USA';
    """)

    rows = cursor.fetchall()
    conn.close()
    return rows


def aliasing():
    """
    Demonstrate column aliases.
    """
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            first_name AS FirstName,
            last_name AS LastName,
            title AS JobTitle
        FROM employees;
    """)

    rows = cursor.fetchall()
    conn.close()
    return rows


def case_statement():
    """
    Categorize employees based on country.
    """
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            first_name,
            last_name,
            country,
            CASE
                WHEN country = 'USA' THEN 'Domestic'
                ELSE 'International'
            END AS EmployeeType
        FROM employees;
    """)

    rows = cursor.fetchall()
    conn.close()
    return rows


def string_functions():
    """
    Demonstrate SQL string functions.
    """
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            UPPER(first_name) AS UpperName,
            LOWER(last_name) AS LowerName,
            first_name || ' ' || last_name AS FullName,
            LENGTH(first_name) AS NameLength
        FROM employees;
    """)

    rows = cursor.fetchall()
    conn.close()
    return rows


def numeric_functions():
    """
    Demonstrate SQL numeric functions.
    """
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            COUNT(*) AS TotalEmployees,
            MAX(employee_id) AS HighestID,
            MIN(employee_id) AS LowestID,
            AVG(employee_id) AS AverageID
        FROM employees;
    """)

    row = cursor.fetchone()
    conn.close()
    return row


if __name__ == "__main__":
    print("All Employees")
    print(basic_select())

    print("\nUSA Employees")
    print(select_filter())

    print("\nAliasing")
    print(aliasing())

    print("\nCASE Statement")
    print(case_statement())

    print("\nString Functions")
    print(string_functions())

    print("\nNumeric Functions")
    print(numeric_functions())