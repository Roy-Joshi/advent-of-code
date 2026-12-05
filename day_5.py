# given an input (a list of buttons), I want to run through all 3 button press combinations to see the final number output

# then add up all the dintict numbers together to get the final sum 

# output cannot be negative 

# we don't care about storing the buttons pushed to achieve a specifc number, we just wanna be confident that the number could be achieved with the buttons given

''' 
 TYPES OF BUTTONS

 [A] - Raw_Number

 [*A] - Multiplication_Number

 [/A] - Division_Number

 [A -> B] - Replacement_Number

 [oct] - Octet

 [bksp] - Backspace 

'''

# since you start with 0, the first button has to be a Raw_Number or Replacement_Number (if A is 0) 

# real numbers: [*7] [*5] [bksp] [1->9] [0->2] [9] [7] [oct] [/2]

''' 
 TYPES OF BUTTONS

 [A] - Raw_Number :                     [9] [7]

 [*A] - Multiplication_Number           [*7] [*5]

 [/A] - Division_Number :               [/2]

 [A -> B] - Replacement_Number :        [1->9] [0->2]

 [oct] - Octet :                        [oct]

 [bksp] - Backspace                     [bksp] 

'''

#####################################################################################

from enum import Enum
import math

class BUTTON_TYPE(Enum):
    Raw_Number = 1,
    Multiplication_Number = 2, 
    Division_Number = 3, 
    Replacement_Number = 4, 
    Octet = 5, 
    Backspace = 6

class BUTTON:
    A: int
    B: int
    bt: BUTTON_TYPE

    def __init__(self, raw_button_string: str):
        self.determine_button_type(raw_button_string)


    def determine_button_type(self, raw_button_string: str) -> BUTTON_TYPE:
        if raw_button_string[0] != '[':
            raise ValueError('class BUTTON, def determine_button_type: first character is not [', raw_button_string)
        if raw_button_string[-1] != ']':
            raise ValueError('class BUTTON, def determine_button_type: last character is not ]', raw_button_string)
        raw_button_string = raw_button_string[1:-1]

        if (raw_button_string == 'oct'):
            self.bt = BUTTON_TYPE.Octet
            return 

        if (raw_button_string == 'bksp'):
            self.bt = BUTTON_TYPE.Backspace
            return 

        if (raw_button_string[0] == "*"):
            raw_button_string = raw_button_string[1:]
            try:
                self.A = int(raw_button_string)
                self.bt = BUTTON_TYPE.Multiplication_Number
                return 
            except:
                raise ValueError('class BUTTON, def determine_button_type: Multiplication Check, raw_button_string is not a valid int', raw_button_string)

        if (raw_button_string[0] == "/"):
            raw_button_string = raw_button_string[1:]
            try:
                self.A = int(raw_button_string)
                self.bt = BUTTON_TYPE.Division_Number
                return
            except:
                raise ValueError('class BUTTON, def determine_button_type: Division Check, raw_button_string is not a valid int', raw_button_string)

        if ("->" in raw_button_string):
            raw_button_string_array = raw_button_string.split("->")
            if (len(raw_button_string_array) != 2):
                raise ValueError('class BUTTON, def determine_button_type: Replacement_Number Check, raw_button_string_array is not size 2', raw_button_string, raw_button_string_array)
            try:
                self.A = int(raw_button_string_array[0])
                self.B = int(raw_button_string_array[1])
                self.bt = BUTTON_TYPE.Replacement_Number
                return 
            except:
                raise ValueError('class BUTTON, def determine_button_type: Replacement_Number Check, A or B is not a valid int', raw_button_string, raw_button_string_array)

        else:
            try:
                self.A = int(raw_button_string)
                self.bt = BUTTON_TYPE.Raw_Number
                return 
            except:
                raise ValueError('class BUTTON, def determine_button_type: Raw_Number Check, raw_button_string is not a valid int', raw_button_string)

    
    def implement_button_action(self, current_total: int):
        match self.bt:
            case BUTTON_TYPE.Raw_Number:
                return current_total * 10 + self.A
            case BUTTON_TYPE.Multiplication_Number: 
                return current_total * self.A
            case BUTTON_TYPE.Division_Number:
                return math.floor(current_total / self.A)
            case BUTTON_TYPE.Replacement_Number: 
                return int(str(current_total).replace(str(self.A), str(self.B)))
            case BUTTON_TYPE.Octet: 
                return self.toOctet(current_total)
            case BUTTON_TYPE.Backspace:
                return math.floor(current_total / 10)
        raise ValueError("implement_button_action: no matching type")


    def toOctet(self, current_total: int) -> int:
        octet_divisor = 8 * 8 * 8 * 8 * 8 * 8 * 8 * 8           # 8 ^ 8
        octet_value = 0
        while (current_total > 0):
            full_number_division: int = int(math.floor(current_total / octet_divisor))

            octet_value *= 10
            octet_value += full_number_division

            current_total -= full_number_division * octet_divisor
            octet_divisor /= 8

        return octet_value



def calculate_achieveable_number(current_total: int, number_of_buttons_pressed: int, button_objs: list[BUTTON]):
    if current_total > 0:
        achievable_numbers.add(current_total)

    if number_of_buttons_pressed >= MAX_NUMBER_OF_BUTTONS_PRESSED:
        return

    for button in button_objs:
        new_total = button.implement_button_action(current_total)
        calculate_achieveable_number(new_total, number_of_buttons_pressed + 1, button_objs)



MAX_NUMBER_OF_BUTTONS_PRESSED = 3
achievable_numbers = {0}

def calculate_sum_of_reachable_numbers(buttons) -> int:
    unique_buttons = set()
    for button in buttons:
        unique_buttons.add(button)

    button_objs = []
    starting_buttons: list[BUTTON] = []

    for button in unique_buttons:
        button_obj = BUTTON(button)
        button_objs.append(button_obj)
        if (button_obj.bt == BUTTON_TYPE.Raw_Number):
            starting_buttons.append(button_obj)
        elif (button_obj.bt == BUTTON_TYPE.Replacement_Number and button_obj.A == 0):
            starting_buttons.append(button_obj)

    for starting_button in starting_buttons:
        if (starting_button.bt == BUTTON_TYPE.Raw_Number):
            calculate_achieveable_number(starting_button.A, 1, button_objs)
        elif (starting_button.bt == BUTTON_TYPE.Replacement_Number):
            calculate_achieveable_number(starting_button.B, 1, button_objs)

    sum = 0
    for unique_number in achievable_numbers:
        sum += unique_number
    return sum



actual_numbers = ["[*7]", "[*5]", "[bksp]", "[1->9]", "[0->2]", "[9]", "[7]", "[oct]", "[/2]"]
result = calculate_sum_of_reachable_numbers(actual_numbers)
print(result)