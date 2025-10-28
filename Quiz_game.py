print("LETS PLAY A QUIZ GAME ")
question=input("DO YOU WANT TO PLAY THE GAME:\n")
if question.upper() != "YES":
   print("Get lost you idiot fool mad shit")
   quit() 
else:
    print("OK LETS START :)  \n ")
score = 0
NAME=input("WHAT IS YOUR NAME? \n")
print("\n\n\nHello " + NAME + "!\n")

quiz1=input("WHAT IS CAPITAL OF INDIA ? \n")
if quiz1.upper()=="NEW DELHI":
    print("YOU GOT it CORRECT\n")
    score+=1
else:
    print("INCORRECT the answer was NEW DELHI \n")

quiz1=input("Name the National Reptile of India? \n")
if quiz1.upper()=="KING COBRA":
    print("YOU GOT it CORRECT \n")
    score+=1
else:
    print("INCORRECT the answer was  KING COBRA \n")
    


quiz1=input("Baby frog is known as ?\n")
if quiz1.upper()=="TADPOLE":
    print("YOU GOT it CORRECT\n")
    score+=1
else:
    print("INCORRECT the answer was TADPOLE\n")


quiz1=input(" Name the National tree of India? \n")
if quiz1.upper()=="BANYAN TREE":
    print("YOU GOT it CORRECT\n")
    score+=1
else:
    print("INCORRECT the answer was BANYAN TREE \n")
print("YOU GOT " + str(score) + " ANSWERS CORRECT")
if score==4:
    print("YOU GOT ALL CORRECT YOU ARE GREAT")
print("YOUR IQ PERCENTAGE IS " +str((score/4)*100) +"%.")
print ("\n\n\n THANKS FOR PLAYING "+ NAME +" !!!!!" )