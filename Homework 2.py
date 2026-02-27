try:
    #read imputs
    gross = float(input("Enter gross salary: "))
    children = int(input("Enter number of children: "))

    #determine base tax rate
    if gross < 1000:
        tax_rate = 0.10
    elif gross < 2000:
        tax_rate = 0.12
    elif gross < 4000:
        tax_rate = 0.14
    else:
        tax_rate = 0.18

    #Apply child tax reduction
    if gross < 2000:
        tax_rate -= children * 0.01
    else:
        tax_rate -= children * 0.005

    # Prevent negative tax rate
    if tax_rate < 0:
        tax_rate = 0

    #Calculate net salary
    tax_amount =gross * tax_rate
    net = gross - tax_amount

    print(f"Net salary: {net:.2f}")

except ValueError:
    print("Invalid input! Please enter numeric values only")
