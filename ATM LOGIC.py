# ATM LOGIC
# LOGIN
# SHOW OPTION
# CREATE SUBOPTIONS
#CREATE  SUBOPTION FUNCTION
# 
SENTENCES=("WITHDRAWAL",
"TRANSFER",
"BALANCE INCUIRY",
"DEPOSIT",
"OTHER",
"EXIT")
BALANCE=(5000)
PIN = ("2244")
INPUTED_PIN=input("Input your pin")
if PIN ==INPUTED_PIN:
   for i,SENTENCES in enumerate(SENTENCES,start=1):print(i,SENTENCES)        
   INPUTED_SENTENCE=input("MAKE A CHOICE")
   if INPUTED_SENTENCE=="1":
       WITHDRAWAL_OPTION=("1000","2000","5000","10000","20000")
       for i,WITHDRAWAL_OPTION in enumerate(WITHDRAWAL_OPTION,start=1):print(i,WITHDRAWAL_OPTION)
       AMOUNT=int(input("ENTER AMOUNT"))
       if AMOUNT>=BALANCE:print("insufficient balance")
       else:print("purchase successful")
       GALANE=BALANCE-AMOUNT
       print(f"your balance is",GALANE)
   elif INPUTED_SENTENCE=="3":
       print(BALANCE)
   elif INPUTED_SENTENCE=="2":
     ACCOUNT=int(input("ACCOUNT NO."))
     BANK=input("BANK")
     AMOUNT=int(input("ENTER YOUR AMOUNT"))
     if AMOUNT>=BALANCE:print("insufficient balance")
     else:print ("successful purchase")
   elif INPUTED_SENTENCE=="4":
      DEPOSIT=int(input("ENTER DEPOSIT"))
      BALANCE +=DEPOSIT
      print("SUCCESSFUL DEPOSIT"," NEW BALANCE", BALANCE)
   else:
     print("service not available")
else:
   print("incorrect pin")