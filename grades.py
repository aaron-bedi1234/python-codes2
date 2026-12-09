subject={"aj":"100%","tk":"50%","j":"25%"}
people=3
average=175/3
print(average)
student1=("aj,100%")
student2=("tk,50%")
student3=("j,25")
choice=int(input("choose 1 for aj,2 for tk or 3 for j"))
if choice == 1:
    print(student1)
elif choice == 2:
    print(student2)
elif choice == 3:
    print(student3)
else:
    print("invalid choice")