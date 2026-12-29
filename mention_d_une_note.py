Note = float(input(" ecrire ton note : "))

if Note<0 or Note>20 :
    print (f"Note invalide")
elif Note<10 :
    print (f"non admis")
     
elif Note>=10 and Note<12  :
    print (f"Passable")
elif Note>=12 and Note<14  :
    print (f"Assez bien")
elif Note>=14 and Note<16 :
    print (f"bien")  
else :
    print (f"tres bien")                          