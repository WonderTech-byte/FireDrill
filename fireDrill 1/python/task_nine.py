first_factor = 1
second_factor =1
sum_of_first_multiple =0;
sum_of_second_multiple =0;

for count in range(5):
    for number in range(4, 11, 4):
        if number == 4:
            first_factor *=number
            sum_of_first_multiple += first_factor;


for count in range(5):
    for number in range(4, 11, 4):
        if number != 4:
            second_factor *=number
            sum_of_second_multiple += second_factor;


sum_of_first_multiple = sum_of_first_multiple + sum_of_second_multiple
square_of_both_multiple = sum_of_first_multiple ** 2
print(square_of_both_multiple)
        
