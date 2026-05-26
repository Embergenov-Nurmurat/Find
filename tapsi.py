import random

print("\nKompyuter 3 san oyladi solardi tabin\n")
c = []

s1 = random.randint(1,9)
s2 = random.randint(1,9)
s3 = random.randint(1,9)

ko = str(s1) + str(s2) + str(s3) 

# print(ko)

while True:
    o = int(input('\nSandi tabin: '))
    c.append(o) 

    if (s1 in c):
        print(f'{s1}**  qalgan sanlardi tabin')
    if (s2 in c):
        print(f'*{s2}*  qalgan sanlardi tabin')
    if (s3 in c):
        print(f'**{s3}  qalgan sanlardi tabin')
    if ko == str(o):
        print('\nMaladec siz sandi duris tapdiniz')
        break