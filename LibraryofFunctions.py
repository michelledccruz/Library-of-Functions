def functionOne():
    print("My Student ID is miccru0585")

def functionTwo():
    firstNumber = float(input("Enter the first number: "))
    secondNumber = float(input("Enter the second number: "))
    numberSum = firstNumber + secondNumber
    print("The sum of n1 and n2 is", numberSum)
    return numberSum

def functionThree(numberSum):
    if numberSum > 5:
        print("The sum is greater than 5.")
    else:
        print("The sum is 5 or less.")
    return 585

def functionFour(studentNumber):
    print("functionFour received the value of", studentNumber)

def main():
    # Calls functionOne to display the student ID.
    functionOne()
    # Calls functionTwo and stores the returned sum in a variable.
    returnedSum = functionTwo()
    #Calls functionThree, passes the sum, and stores the returned student number.
    returnedStudentNumber = functionThree(returnedSum)
    # Prints the value returned from functionThree and then calls functionFour.
    print("functionThree returned the value of", returnedStudentNumber)
    functionFour(returnedStudentNumber)

main()
