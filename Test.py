s="A man, a plan, a canal: Panama"
string="".join(char for char in s if char not in "' ',:;")
print(string)
if string==string[::-1]:
    print("Hello")

