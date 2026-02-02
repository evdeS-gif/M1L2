import random

chars = '+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890'
my_password= ''
len_password=int(input('sifrenin ne kadar uzun olucagini gir: '))
for i in range(len_password):
    my_password += random.choice(chars)
print(my_password)




