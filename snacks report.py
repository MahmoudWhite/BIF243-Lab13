sold={}
kind={}
try:
    with open("Snacks.txt","r") as file:
        count=0
        for line in file:
            field=line.strip().split(",")
            try:
                field[2]=int(field[2])
                count+=1
            except ValueError:
                continue
            if field[0] in sold:
                sold[field[0]]+=field[2]
            else:
                sold[field[0]]=field[2]
            if field[1] in kind:
                kind[field[1]].append(field[0])
            else:
                kind[field[1]]=[field[0]]
except FileNotFoundError:
    print (" File not found .")

print(count)
print(sold)
print(kind)
print(len(kind['chips']))

with open("big.txt","w") as files:
    for i in sold:
        if sold[i] >=3:
            files.write(i+"\n")
