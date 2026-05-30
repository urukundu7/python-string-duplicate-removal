uk=input("Enter any string :")
l=[]
for p in uk:
   if p not in l:
       l.append(p)
       
output="".join(l)   
print(output)     

