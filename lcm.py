a=int(input("Enter the number: "))
lcm=1
b=a
i=2
while (i<a+1):
    if(int(b%i)==0):
        lcm=lcm*i
        b=b/i
    else:
        i+=1
print("LCM: ", lcm)