# Реалізуйте програму, яка визначає, чи є введене користувачем число простим.

def is_prime_number(input_number) -> str:
    if input_number <= 1:
        return f"Число {input_number} не є ні простим, ні складеним.\n"
    
    for i in range(2, int(input_number ** 0.5) + 1):
        if (input_number % i) == 0:
            return f"Число {input_number} не є простим.\n"
    return f"Число {input_number} просте.\n"