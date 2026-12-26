name=str(input("what is your name? "))    
cow=int(input("how many cows do you have?"))
gold=float(input("How much gold you hold?"))
families=int(input("How many families are there"))
cowsperfamily=int(cow/families)   #calculate cows per families
cowsleftover=int(cow%families)    #calculate cows left over
goldperfamily=float(gold/families)  
cows=int(cowsperfamily*500)
golds = goldperfamily * 2000
onefamilyshare = cows + golds
print("Gifts from", name)   # put this under the border
print(30*"-")
print("cows  per  family",cowsperfamily)
print("cows left over",cowsleftover,"left over")
print("gold per  family",goldperfamily,"gold each")
print("one family share",onefamilyshare,".")