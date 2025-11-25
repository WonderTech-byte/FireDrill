first_factor = 1
second_factor =1
for count in range(5):
    for number in range(4, 11, 4):
        if number == 4:
            first_factor *=number
            print(first_factor, end =" ")

for count in range(5):
    for number in range(4, 11, 4):
        if number != 4:
            second_factor *=number
            print(second_factor,  end=" ")

print()
        
