#import files:-
import reuse
import bal_inq
import cash_wit

# # #after we insert the our card:-
# # #options showing on machine screen
options = ["Balance Enquiry", "Cash Withdraw"]

def startAtmFun():
    print("Please Insert Your Card!")
    myVCode = reuse.humanCheck() #viw human code
    endVer = reuse.verifyUs(myVCode) #verify human code
    choseOption = reuse.selectTransiction(options) #print options

startAtmFun()
# # recipt

# # balEnqrecipt = {
# #     "Name: " = reuse.myInfo["AccHolderName"],
# #     "AC No." = reuse.myInfo["AccNumber"]
# #     # "Debit Amt" = debAmount,
# #     # "Avalible Amt" = remainAmt
# # }