print("Character\tDecimal\tBinary\t\Hexadecimal\tOctal")
print("-----------------------------------------------")
for i in range(256):
    ch = chr(i)
    print(ch,"\t\t",i,"\t",bin(i),"\t",hex(i),"\t\t",oct(i))
