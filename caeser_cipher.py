
def encode(text):
    for j in text:
        k=ord(j[0])+1
        print(chr(k))
p="PTCUBR"
print(encode(p))

def decode(text):
    for t in text:
        m=ord(t[0])-1
        print(chr(m))

print(decode("BMETXIO"))


y = "ABC"
for i in y:
    t=ord(i[0])+1
    print(chr(t))

z = "IHTBC"
for i in z:
    w=ord(i[0])-1
    print(chr(w))


