import reuse
#cash withdrawal
#enter amount for withdraw

def needOfAmt():
    min_AcBal = 1000

    #functionality of withdraw process
    totalBal = reuse.balance
    print("Total Balance: ", totalBal)
    debAmtOf = int(input("Enter, Witdraw amount is: "))

    if totalBal >= debAmtOf:
        availAmt = totalBal - debAmtOf
        print("Availabel Amt.: ", availAmt)

        if availAmt < min_AcBal:
            print("Maintain Min. Balance")
    else:
        print("Total Balance: ", totalBal)
        print("Amount is low!")

# needOfAmt()