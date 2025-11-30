d = "1234"

print(d.isdigit())
print(d.isdecimal())

a = "\u0030" #unicode for 0
b = "\u0047" #unicode for G

print(a.isdigit())
print(a.isdecimal())

print(b.isdigit())
print(b.isdecimal())

## -ve values
print("-1".isdigit())