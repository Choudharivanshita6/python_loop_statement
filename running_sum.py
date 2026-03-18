l2 = list(range(1,100))

prvValue  = 0

for l2Value in l2:
    currentAdd = prvValue + l2Value
    prvValue = currentAdd
    print(f' prvValue = {prvValue}, currentAdd  = { currentAdd } , l2Value = {l2Value}')
    print()

    print('for loop Start')
    for l2Value in l2 :
     CurrentAdd = prvValue + l2Value
    prvValue = currentAdd
    print(f' prvValue = {prvValue}, currentAdd  = { currentAdd } , l2Value = {l2Value}')
    print()

    print ('end loop')