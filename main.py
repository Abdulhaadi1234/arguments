def cl(amount,tip):
    total = amount*(1+0.01*tip)
    total = round(total,2)
    print(total)
cl(2000,100)    