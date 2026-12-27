#?human check varification
import random
def humanCheck():
    codeOfVer = random.randint(10,50)
    print(f'Are you human so enter this code: {codeOfVer}')
    return codeOfVer

# myVCode = humanCheck()

def verifyUs(myVCode):
    verifyCD = int(input("Enter Human Code: "))

    if verifyCD == myVCode:
        return True
    else:
        print("Wrong Verification Code Entered")

# endVer = verifyUs()

# check account type
def myAccType(endVer):
    if endVer:
        typeOfAc = {
            0 : "Saving",
            1 : "Current"
        }

        choseType = int(input("0: Saving 1: Current "))

    if choseType in typeOfAc:
        chosedType = (typeOfAc[choseType])
        print(chosedType)
    else:
        print("Something went wrong")

#select options: which type transiciton(bal. enq or Cash withdraw)
def selectTransiction(options, endVer):
    select = int(input("0: Bal. Enquiry 1: Cash Withdraw "))
    n = len(options)
    
    for i in range(select,select +1):
        if i<n:
            accessOptOf = options[i]
            print(accessOptOf)
            myAccType(endVer) 
            myPin() #myPin function's functionality use here

        else:
            print("Option Invalid!")

#PIN setup:
def myPin():
    pinOfCard = int(input("Enter Pin: "))
    #more functionality of pin is pending means 4 digits, non repitative digits


# generate random 10 digits account number
AccountNum = random.randint(1005020300, 1005020500)

# create personal data

myInfo = {
    # "AccType" : 0, for now it is not complete, beacuse its very complax
    "AccHolderName" : input("Enter Name: "),
    "AccNumber" : AccountNum
}



# genrate random use for balance

balance = random.randrange(2000,10000)
