# coding: cp1257

print("*** Arvu uurimine ***")
print()
while True:
    try:
        arv = abs(int(input("Sisesta täisarv => ")))
        break
    except ValueError:
        print("See ei ole täisarv")
if arv == 0:
    print("Nulliga pole mõtet midagi teha")
else:
    b = arv
    summa = 0
    suurim = 0
    while b > 0:
        number = b % 10
        summa += number
        if number > suurim:
            suurim = number
        b = b // 10
    print("Numbrite summa:", summa)
    print("Suurim number:", suurim)
    print()
    b = arv
    tagurpidi = 0
    while b > 0:
        tagurpidi = tagurpidi * 10 + b % 10
        b = b // 10
    print("Tagurpidi arv:", tagurpidi)
    if tagurpidi == arv:
        print("Arv on palindroom")
    else:
        print("Arv ei ole palindroom")

    if summa % 3 == 0:
        print("Arv jagub 3-ga")
    else:
        print("Arv ei jagu 3-ga")

#1. While true lõpus oli puudu koolon
#2. Arvu sisestamisel puudus üks lõpetav sulg
#3. Arv =="0" asemel peab olema arv == 0.
#4. Suurim == 0 asemel, suurim = 0, kuna on vaja määrata muutuja väärtus.
#5. b / 10 asemel b % 10, et saada arvu viimane number.
#6. summa =+ number asemel  summa += number, et numbrid kokku liita.
#7. number < suurim asemel number > suurim, sest otsin suurimat numbrit.
#8. Numbrite summa print-lauses puudus koma.
#9. Enne teist while-tsüklit lisasin b = arv, sest b väärtus oli 0.
#10. tagurpidi = arv asemel tagurpidi == arv, sest võrdlen väärtusi
#11. Viimase else-lause lõpus puudus koolon.
#12. Mitte print("Arv on palindroom') vaid ("Arv on palindroom")
#13. Lisasin ka if summa % 3 == 0, et kontrolliks kas arv jagub ka kolmega.
