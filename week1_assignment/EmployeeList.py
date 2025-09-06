def print_formatted_employees():
    """
    Prints employee names with formatted numbering.
    """
    employees = ["Alice Cooper", "Bob Marley", "Charlie Parker", 
                 "Diana Ross", "Elvis Presley"]
    
    print("EMPLOYEE DIRECTORY")
    print("=" * 20)
    
    for index, name in enumerate(employees, start=1):
        print(f"{index}. {name}")

# Call the function
print_formatted_employees()