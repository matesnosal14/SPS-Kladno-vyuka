slovo = "mississippi"


pocet_slov = {}
for pocet_slov1 in set(slovo):
    pocet_slov[pocet_slov1] = slovo.count(pocet_slov1)

print(pocet_slov)

for pismeno, pocet in pocet_slov.items():
    
    print(pismeno , pocet)
