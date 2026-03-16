a=int(input("Xahis olunur ededi girin: "))

prime=True

for i in range(2, a):
    if a%i==0:
        prime=False
        break

if prime==True:
    print(f"{a} ededi sadedir!")

else:
    print(f"{a} ededi sade deyil!")

