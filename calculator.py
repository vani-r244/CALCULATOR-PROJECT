#importing modules
import addition
import subtraction
import multiplication
import division
import modulusDivision
operations = (
    "1.Addition \n",
    "2.subtraction \n",
    "3.multiplication \n",
    "4.Division \n",
    "5.Modulus Division \n",
)



# main function
if __name__ ==" __main__":
    print(*operations)
    choice = int(input("please select your operation: "))
    if choice == 1:
        a, b = map(int, input("please enter two values with spaces: ").split())
        res = addition.add(a, b)
        print("sum of two numbers is: ", res)
    elif choice == 2:
        a, b = map(int, input("please enter two values with spaces: ").split())
        res = subtraction.sub(a, b)
        print("sub of two numbers is: ", res)
    elif choice == 3:
        a, b = map(int, input("please enter two values with spaces: ").split())
        res = multiplication.mul(a, b)
        print("mul of two numbers is: ", res)
    elif choice == 4:            
        a, b = map(int, input("please enter two values with spaces: ").split())
        res = division.div(a, b)
        print("div of two numbers is: ", res)
    elif choice == 5:
        a, b = map(int, input("please enter two values with spaces: ").split())
        res = modulusDivision.modDiv(a, b)
        print("Modulus div of two numbers is: ", res)           
    else:
        print("please select in between 1 - 5")