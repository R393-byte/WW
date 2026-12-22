#def print_text(text: str) -> None:
#    print(text
#ww = 67
#ee = 52
#def sum_number(ww, ee) -> None:
 #   print(ww + ee)



#sum_number(4, 5)
#def conc_text(text_1, text_2) -> None:
#    print(text_1 + text_2)
#conc_text(text_2 ="text_2", text_1 = "text_1")





#def print_fig(a: int, b: int) -> None:
#    print("*" * a)
#    for i in range(b - 2):
#        print("*" + " " * (a - 2) + "*")
#    print("*" * a)

#print_fig(5, 4)



#def buh_oper(many: float) -> float:
#    result = many - 200
#    result -= 400
#    result -= 1500
 #   return result


#
#print(buh_oper(6000))
#
# print(result)

#def find_max(numbers):

#    if not numbers:
#        return None


#    max_num = numbers[0]

#    for num in numbers:
#        if num > max_num:
#            max_num = num
#    return max_num


#my_list = [42, 2, 67, -52]  

#print(find_max(my_list))


# Написати функцію, яка приймає список і
# повертає список, який містить тільки
# унікальні елементи вихідного списку

def get_unique_elements(items: list) -> list:
    return list(dict.fromkeys(items))


numbers = [3, 1, 2, 3, 4, 2, 5, 1]
print(get_unique_elements(numbers))