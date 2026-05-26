# Kiosk HR - Cap nhat ho so & Danh gia KPI
# TechCorp - He thong tu phuc vu

print("=" * 42)
print("   KIOSK HR: CAP NHAT HO SO & DANH GIA KPI")
print("=" * 42)

# Vong lap ngoai: nhap nhieu nhan vien
continue_input = "y"
while continue_input == "y":

    print()
    print("[Nhap thong tin nhan vien]")

    # --- 1. Employee ID (khong duoc de trong) ---
    while True:
        employee_id = input("1. Enter Employee ID: ")
        if employee_id != "":
            break
        print("[!] LOI: ID khong duoc de trong!")

    # --- 2. Ho ten (khong duoc de trong) ---
    while True:
        employee_name = input("2. Enter Full Name: ")
        if employee_name != "":
            break
        print("[!] LOI: Ten khong duoc de trong!")

    # --- 3. Luong hien tai (phai > 0) ---
    while True:
        current_salary = float(input("3. Enter current Salary in VND (Number > 0): "))
        if current_salary > 0:
            break
        print("[!] LOI: Luong khong the la so am hoac bang 0. Vui long nhap lai!")

    # --- 4. Diem KPI (phai tu 1.0 den 5.0) ---
    while True:
        performance_score = float(input("4. Enter Performance Score (1.0 to 5.0): "))
        if 1.0 <= performance_score <= 5.0:
            break
        print("[!] LOI: Diem KPI phai nam trong khoang tu 1.0 den 5.0!")

    # --- 5. So nam kinh nghiem (phai >= 0) ---
    while True:
        experience_years = int(input("5. Enter Year of Experience (Integer >= 0): "))
        if experience_years >= 0:
            break
        print("[!] LOI: So nam kinh nghiem phai >= 0!")

    # --- In ho so dien tu ---
    print()
    print("=" * 42)
    print("           E-PROFILE CAP NHAT")
    print("=" * 42)
    print("- ID:", employee_id)
    print("- Name:", employee_name)
    print("- Salary:", current_salary, "VND")
    print("- KPI Score:", performance_score, "/ 5.0")
    print("- Experience:", experience_years, "years")

    # --- In log he thong ---
    print("=" * 42)
    print("            IT SYSTEM LOG")
    print("=" * 42)
    print("employee_id        |", type(employee_id))
    print("employee_name      |", type(employee_name))
    print("current_salary     |", type(current_salary))
    print("performance_score  |", type(performance_score))
    print("experience_years   |", type(experience_years))
    print("-" * 42)

    # Hoi co tiep tuc khong
    continue_input = input("Do you want to enter another employee? (y/n): ")

print("Dang tat Kiosk... Tam biet!")