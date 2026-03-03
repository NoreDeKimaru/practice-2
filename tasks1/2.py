# === Завдання 2 ===

def number_to_str(num):
    if num == 0:
        return "0"
    
    result = ""
    is_negative = num < 0
    n = abs(num)                     
    
    while n > 0:
        digit = n % 10              
        result = chr(ord('0') + digit) + result  
        n = n // 10                
    
    if is_negative:
        result = "-" + result
    return result

# Тест
print(number_to_str(12345))  
print(number_to_str(-987))   
print(number_to_str(0))      