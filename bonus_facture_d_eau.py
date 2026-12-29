Volume =float(input( " le volume en m³ : "))
if Volume < 0 :
    print(f"le volume est incorect")
elif Volume<=6 :
    A_payant = Volume*2
    print(f"A payant {A_payant:.2F}")
elif Volume >6 and Volume<=20 :
    A_payant = 6 * 2 + (Volume - 6) *5
    print(f"A payant {A_payant:.2F}")
else :
    A_payant = 6 * 2 + 14 *5 + (Volume - 20 ) * 8
    print(f"A payant {A_payant:.2F}")

