def Bank_One_Year_Balance_1(a, b):
    result = ((a * 0.25) * 9) + (b * 0.25)
    return result

def Bank_N_Year_Balance_1(a, b, c, d):
    result = ((a * 0.25) * (c * 9 + d) + ((b * 0.25) * c))
    return result

def Bank_One_Year_Balance_2(a):
    result = ((a * 0.25) * 12)
    return result

def Bank_N_Year_Balance_2(a, c):
    result = (a * 0.25) * (c * 12)
    return result

dollar = 469.62
euro = 542.09
print(f"Dollar Price ($): $1 = {dollar}₸.")
print(f"Euro Price (€): €1 = {euro}₸.")
print("------ Price can be not accurate. So please check the price information in official sources. ------")
print("-----------------------")

while True:

    salary = float(input("Enter your salary: "))
    is_vacation_salary = input("Do you have vacation payment? [Yes] or [No]: ")

    if (is_vacation_salary == "Yes") or (is_vacation_salary == "yes"):
        vacation_salary = float(input("Enter your vacation payment: "))
        year = int(input("Enter years that you want to save for: "))
        print("-------------------------------------------")

        print("Additionally enter months that you want to save for.")
        month = int(input("Write 0 if the number is 0. Number must be greater than 0 and less than 9: "))

        if month == 0:
            print("-------------------------------------------")
            print(f"Your estimated Bank balance in 1 Year (₸-KZT): ₸ {Bank_One_Year_Balance_2(salary)}.")
            print("-------------------------------------------")

            print(f"Your estimated Bank Balance in {year} Year: ₸ {Bank_N_Year_Balance_2(salary, year)} ; $ {Bank_N_Year_Balance_2(salary, year) // dollar} ; € {Bank_N_Year_Balance_2(salary, year) // euro}.")
            print("-------------------------------------------")
        else:
            print("-------------------------------------------")
            print(f"Your estimated Bank balance in 1 Year (₸-KZT): ₸ {Bank_One_Year_Balance_1(salary, vacation_salary)}.")
            print("-------------------------------------------")

            print(f"Your estimated Bank Balance in {year} Year and {month} months: ₸ {Bank_N_Year_Balance_1(salary, vacation_salary, year, month)} ; $ {Bank_N_Year_Balance_1(salary, vacation_salary, year, month) // dollar} ; € {Bank_N_Year_Balance_1(salary, vacation_salary, year, month) // euro}.")
            print("-------------------------------------------")
    elif (is_vacation_salary == "No") or (is_vacation_salary == "no"):
        year = int(input("Enter years that you want to save for: "))

        print("-------------------------------------------")
        print(f"Your estimated Bank balance in 1 Year (₸-KZT): ₸ {Bank_One_Year_Balance_2(salary)}.")
        print("-------------------------------------------")

        print(f"Your estimated Bank Balance in {year} Year: ₸ {Bank_N_Year_Balance_2(salary, year)} ; $ {Bank_N_Year_Balance_2(salary, year) // dollar} ; € {Bank_N_Year_Balance_2(salary, year) // euro}.")
        print("-------------------------------------------")
