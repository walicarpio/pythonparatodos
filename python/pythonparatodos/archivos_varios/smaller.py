small_so_far = 100
print ("Antes", small_so_far)
for the_num in [9, 41, 12, 3, 74, 15]:
    if the_num < small_so_far :
        small_so_far = the_num
    print (small_so_far, the_num)

print ("Despues", small_so_far)