Prix_au_compteur = float(input ("prix de compteur est : "))
heur = float(input ("l'heur de course  est : ")) 

if heur<0 or heur>23 or Prix_au_compteur<0 :
    print (f" erreure le prix ou l'heur invalide ")
elif heur >= 20 or heur < 6 :
    a_payer = Prix_au_compteur*1.5
    print(f" A payant {a_payer:.2f} dhs " )
else : 
     a_payer = Prix_au_compteur
     print(f" A payant {a_payer:.2f} dhs " )