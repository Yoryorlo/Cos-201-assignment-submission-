# Student Name: Adeyanju Ayomide
# Course: Computer science
# Assignment: Tax Calculator

print("TAX CALCULATOR PROGRAM")
print("----------------------")

# Ask for filing status
print("\nChoose your filing status:")
print("0 - Single")
print("1 - Married filing jointly")
print("2 - Married filing separately")
print("3 - Head of household")

# Get user input
status = int(input("Enter status (0-3): "))
money = float(input("Enter your taxable income: $"))

# Start with tax = 0
tax = 0

# SINGLE
if status == 0:
    if money <= 8350:
        tax = money * 0.10
    elif money <= 33950:
        # First part at 10%, rest at 15%
        tax = 8350 * 0.10 + (money - 8350) * 0.15
    elif money <= 82250:
        # First two brackets + new part
        tax = 8350 * 0.10 + (33950 - 8350) * 0.15 + (money - 33950) * 0.25
    elif money <= 171550:
        # Three brackets + new
        tax = 8350 * 0.10 + (33950 - 8350) * 0.15 + (82250 - 33950) * 0.25 + (money - 82250) * 0.28
    elif money <= 372950:
        # Four brackets + new
        tax = 8350 * 0.10 + (33950 - 8350) * 0.15 + (82250 - 33950) * 0.25 + (171550 - 82250) * 0.28 + (money - 171550) * 0.33
    else:
        # All brackets
        tax = 8350 * 0.10 + (33950 - 8350) * 0.15 + (82250 - 33950) * 0.25 + (171550 - 82250) * 0.28 + (372950 - 171550) * 0.33 + (money - 372950) * 0.35

# MARRIED JOINT
elif status == 1:
    if money <= 16700:
        tax = money * 0.10
    elif money <= 67900:
        tax = 16700 * 0.10 + (money - 16700) * 0.15
    elif money <= 137050:
        tax = 16700 * 0.10 + (67900 - 16700) * 0.15 + (money - 67900) * 0.25
    elif money <= 208850:
        tax = 16700 * 0.10 + (67900 - 16700) * 0.15 + (137050 - 67900) * 0.25 + (money - 137050) * 0.28
    elif money <= 372950:
        tax = 16700 * 0.10 + (67900 - 16700) * 0.15 + (137050 - 67900) * 0.25 + (208850 - 137050) * 0.28 + (money - 208850) * 0.33
    else:
        tax = 16700 * 0.10 + (67900 - 16700) * 0.15 + (137050 - 67900) * 0.25 + (208850 - 137050) * 0.28 + (372950 - 208850) * 0.33 + (money - 372950) * 0.35

# MARRIED SEPARATE
elif status == 2:
    if money <= 8350:
        tax = money * 0.10
    elif money <= 33950:
        tax = 8350 * 0.10 + (money - 8350) * 0.15
    elif money <= 68525:
        tax = 8350 * 0.10 + (33950 - 8350) * 0.15 + (money - 33950) * 0.25
    elif money <= 104425:
        tax = 8350 * 0.10 + (33950 - 8350) * 0.15 + (68525 - 33950) * 0.25 + (money - 68525) * 0.28
    elif money <= 186475:
        tax = 8350 * 0.10 + (33950 - 8350) * 0.15 + (68525 - 33950) * 0.25 + (104425 - 68525) * 0.28 + (money - 104425) * 0.33
    else:
        tax = 8350 * 0.10 + (33950 - 8350) * 0.15 + (68525 - 33950) * 0.25 + (104425 - 68525) * 0.28 + (186475 - 104425) * 0.33 + (money - 186475) * 0.35

# HEAD OF HOUSEHOLD
elif status == 3:
    if money <= 11950:
        tax = money * 0.10
    elif money <= 45500:
        tax = 11950 * 0.10 + (money - 11950) * 0.15
    elif money <= 117450:
        tax = 11950 * 0.10 + (45500 - 11950) * 0.15 + (money - 45500) * 0.25
    elif money <= 190200:
        tax = 11950 * 0.10 + (45500 - 11950) * 0.15 + (117450 - 45500) * 0.25 + (money - 117450) * 0.28
    elif money <= 372950:
        tax = 11950 * 0.10 + (45500 - 11950) * 0.15 + (117450 - 45500) * 0.25 + (190200 - 117450) * 0.28 + (money - 190200) * 0.33
    else:
        tax = 11950 * 0.10 + (45500 - 11950) * 0.15 + (117450 - 45500) * 0.25 + (190200 - 117450) * 0.28 + (372950 - 190200) * 0.33 + (money - 372950) * 0.35

else:
    print("Oops! That status is not valid.")
    # Program will end with tax = 0

# Show results
print("\n--- RESULTS ---")
print(f"Income: ${money}")
print(f"Your tax is: ${tax:.2f}")

# Try to calculate percentage (might fail if money is 0)
if money > 0:
    percent = (tax / money) * 100
    print(f"That's {percent:.1f}% of your income")
else:
    print("Percentage can't be calculated with zero income")

print("----------------------")