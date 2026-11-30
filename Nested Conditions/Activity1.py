attendance=int(input("Enter your attendance:"))
if attendance>=75:
    print("You can attend the exam.")
else:
    cause=input("Was it a medical cause?(Y/N)")
    if cause=='Y':
        print("You can attend the exam.")
    else:
        print("You cannot attend the exam.")