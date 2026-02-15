print("WELCOME TO ABC BANK")
print("Account:")
print("1.create a new account")
print("2.already have an account")

a=int(input("enter your choise(1/2):"))
if a==1:
    aname=input("enter you name:")
    dob=input("enter your dob(dd/mm/yyyy):")
    fname=input("enyer your father's name:")
    amt=int(input("enter your initial deposit in your account:"))
    print("Which type of account do you want to open?:")
    print("1.saving deposit account")
    print("2.current deposit account")
    print("3.reccuring deposit account")
    print("4.fixed deposit account")

    at=input("enter your choice(1/2/3/4):")

    print(aname,"your accont has been created your account number is 2396")
    print("")

    
elif  a==2:
    amt2=234000
    e=int(input("enter your account number:"))
    if e==1234 or 3456 or 5678 or 4664 or 8656 or 7843 or 7533 or 1009 :
        print("you have an account in our bank")
        print("your current balace is: 234000")
    else:
        print("you dont have an account in our bank: ")
        print("")
else:
    print("invalid input")
    print("")

    




while True:
    print("")
    print("")
    print("="*90)
    print("what services do you want")
    print("1.withdraw money")
    print("2.deposit money")
    print("3.loan")
    print("4.transfer money")
    print("5.EXIT")
    i=int(input("enter your choice(1/2/3/4/5):"))
    if i==1:
        w= int(input("enter the amount you want to withdraw:"))
        while True:
            ac=int(input("enter your account number:"))
            if a==1:
                if ac!= 2396:
                    print("try again")
                else:
                    print("")
                    break
            else:
                if ac!= e:
                    print("try again")
                else:
                    print("")
                    break
        if a==1:
            if w<=amt:
                amt=amt-w
                print("you withrawed",w,"and now your balance is",amt)
                print("")
            else:
                print("insufficent amount your balance is ",amt)
                print("")
        else:
            if w<=amt2:
                amt2=amt2-w
                print("you withrawed",w,"and now your balance is",amt2)
                print("")
            else:
                print("insufficent amount your balance is ",amt2)
                print("")
        
    elif i==2:
        de=int(input("enter amount you want to deposit:"))
        while True:
            ac=int(input("enter your account number:"))
            if a==1:
                if ac!= 2396:
                    print("try again")
                else:
                    print("")
                    break
            else:
                if ac!= e:
                    print("try again")
                else:
                    print("")
                    break
        if a==1:
            amt=amt+de
            print("you deposited",de,"your current balance is",amt)
        else:
            amt2=amt2+de
            print("you deposited",de,"your current balance is",amt2)

    elif i==3:
        print("1.view loan details")
        print("2.apply for loan")
        l=int(input("enter your choice(1/2):"))
        if l==1:
            print("loan details")
            print("1.home loan intrest-9% per annum")
            print("2.education loan intrest-8% per annum")
            print("3.car loan intrest-10% per annum")
            print("4.personal loan intrest-12% per annum")
            print("")
        elif l==2:
            print("loan details")
            print("1.home loan intrest-9% per annum")
            print("2.education loan intrest-8% per annum")
            print("3.car loan intrest-10% per annum")
            print("4.personal loan intrest-12% per annum")
            c=int(input("which loan would you choose(1/2/3/4):"))
            print("")
            while True:
                ac=int(input("enter your account number:"))
                if a==1:
                    if ac!= 2396:
                        print("try again")
                    else:
                        print("proceed")
                        break
                else:
                    if ac!= e:
                        print("try again")
                    else:
                        print("proceed")
                        break
            if c==1:
                r=9
            elif c==2:
                r=8
            elif c==3:
                r=10
            elif c==4:
                r=12
            else:
                print("invalid input")
            p=int(input("enter your amount:"))
            t=int(input("enter for how much time you want your emi to be(in years):"))
            r=r/(12*100)
            t=t*12
            emi=(p*r*pow(1+r,t))/(pow(1+r,t)-1)
            sa=int(input("enter your monthly income:"))
            if (sa*90/100)<emi:
                print("loan disapproved")
            else:
                print("your monthly emi is",emi,"for",t,"months")
                print("")
            

    elif i==4:
        while True:
            ac=int(input("enter your account number:"))
            if a==1:
                if ac!= 2396:
                    print("try again")
                else:
                    print("proceed")
                    break
            else:
                if ac!= e:
                    print("try again")
                else:
                    print("proceed")
                    break
        while True:
            rc=int(input("enter reciver account number:"))
            if rc>9999 and rc<1000 or rc==ac:
                print("try again")
            else:
                print("")
                break
        b= int(input("enter the amount you want to transfer:"))
        if a==1:
            if b<=amt:
                amt=amt-b
                print(b,'your money has been trancfered succesfully')
                print("balance:",amt)
            else:
                print("insufficent amount your balance is ",amt)
                print("")
        else:
            if b<=amt2:
                amt2=amt2-b
                print(b,'your money has been trancfered succesfully')
                print("balance:",amt2)
                
            else:
                print("insufficent amount your balance is ",amt2)
                print("")
            
            
                    

            
               
    elif i==5:
        print("EXITING.....")
        break
else:
    print("inalid input")


print("======THANK YOU VISI US AGAIN======")
