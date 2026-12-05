age = int(input("Enter your age: "))
laptop = input("Do you have a laptop? (yes/no): ").strip().lower()
gpa = float(input("Enter your GPA: "))

if age >= 18 and laptop == "yes" and gpa >= 3.0:
    print("You are eligible for admission.")
elif laptop == "no" and gpa >= 3.5:
    print("You are eligible for admission.")
else:
    print("You are not eligible for admission.")