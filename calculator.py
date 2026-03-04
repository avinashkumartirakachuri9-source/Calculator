def calculator():
    start=input("Can we start Calculating Numberss...... (Y/N) :").upper().strip()
    if start in ("Y","YES"):
        result=int(input("Enter the number :"))
        while True:
            a=input("Enter the Operation +,-,*,/ or EC to exit :").strip().upper()
            if a=="EC":
                print("Closing the calculator....")
                break
            else:
                while a not in ("+","-","*","/"):
                    if a=="EC":
                        print("Closing the calculator....")
                        return
                    print("Invalid operation")
                    a=input("Enter the Operation +,-,*,/ or EC to exit :").strip().upper()
            second=int(input("Enter the number :"))
            if a=="+":
                result=result+second
                print(f"The sum of the numbers + :{result}")
            elif a=="-":
                result=result-second
                print(f"The difference of the numbers - :{result}")
            elif a=="*":
                result=result*second
                print(f"The multiplication of the numbers * :{result}")
            elif a=="/":
                while second==0:
                    print("The value cannot divided by 0")
                    second=int(input("Enter the number :"))
                result=result//second
                print(f"The division of the numbers / :{result}")
calculator()