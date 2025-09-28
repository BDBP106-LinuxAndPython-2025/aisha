s = "   Hello World!"
i=0
while i<len(s) and s[i]==" ":
    i+=1
s_trimmed=s[i:]
print(f"  '{s_trimmed}'")
