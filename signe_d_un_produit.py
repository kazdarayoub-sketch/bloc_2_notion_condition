Premier_nombre = float(input(" saisir le premier nombre : "))
deuxiem_nombre = float(input(" saisir la  deuxiem_nombre : "))
if Premier_nombre<0 and deuxiem_nombre<0 or Premier_nombre>0 and deuxiem_nombre>0 :
    print(f" le produit de cette deux nombre et positif") 
elif   Premier_nombre<0 and deuxiem_nombre>0 or Premier_nombre>0 and deuxiem_nombre<0 :
    print(f" le produit de cette deux nombre et negatif")
else :
     print(f" le produit de cette deux nombre et null")   
