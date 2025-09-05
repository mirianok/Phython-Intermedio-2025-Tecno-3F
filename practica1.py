
conjunto1 = {1000,2000,3000,4000,5000}
conjunto2 = {1000,1500,2000,2500,3000}

conjunto3 = conjunto1 | conjunto2
print(conjunto3)

print(conjunto1 & conjunto2)

print(conjunto1.symmetric_difference(conjunto2))

print(conjunto1.issubset(conjunto2))

print(len(conjunto1))