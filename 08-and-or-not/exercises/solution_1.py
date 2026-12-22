age = int(input("Age: "))
student = input("Are you a student? ").strip().lower() == "yes"

if age < 18 or student:
    print("Free ticket")
else:
    print("Full price")
