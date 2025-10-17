x=1
cont=0
while x<=20:
    if x%2==0:
        print(x)
        cont=cont+1
        x=x+1
print(f"la cantidad de numero es:{cont}")

cont=0
for n in range(1,21):
    if n%2==0:
        print(n)
        cont=cont+1
print(f"la cantidad de multiplos es:{cont}")