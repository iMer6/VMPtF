import first_task
import second_task
import third_task

def main():
    third()

def first():
    while True:
        f_input = input("Введіть перше число (або натисніть [Y] для виходу): ")
        
        if f_input.lower() in ['Y', 'y']: break
        
        try: f_input = float(f_input)
        except ValueError: print("Помилка! Будь ласка, введіть число.")
        else:
            s_input = input("Введіть друге число (або натисніть [Y] для виходу): ")
            
            if s_input.lower() in ['Y', 'y']: break
            
            try: s_input = float(s_input)
            except ValueError: print("Помилка! Будь ласка, введіть число.")
            else:
                print(first_task.sum_(float(f_input), float(s_input)))

def second():
    while True:
        input_number = input("Введіть ціле число (або натисніть [Y] для виходу): ")
        
        if input_number.lower() in ['Y', 'y']: break
        
        try: input_number = int(input_number)
        except ValueError: print("Помилка! Будь ласка, введіть ціле число.")
        else:print(second_task.is_prime_number(input_number))

def third():
    while True:
        f_input = input("Введіть перше число: ")
        
        try: f_input = float(f_input)
        except ValueError: print("Помилка! Будь ласка, введіть число.")
        else:
            operator: str = input("Виберіть операцію [+, -, *, /]: ")
            
            if operator not in ['+', '-', '*', '/']: print("Такого оператору немає!")
            else:
                s_input = input("Введіть друге число: ")
            
                try: s_input = float(s_input)
                except ValueError: print("Помилка! Будь ласка, введіть число.")
                else:
                    match operator:
                        case "+": print(third_task.Calculator.add(f_input, s_input))
                        case "-": print(third_task.Calculator.subtract(f_input, s_input))
                        case "*": print(third_task.Calculator.multiply(f_input, s_input))
                        case "/": print(third_task.Calculator.divide(f_input, s_input))
                    
if __name__ == "__main__":
    main()
