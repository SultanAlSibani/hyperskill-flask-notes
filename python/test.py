# Write your code here
msg_0 = "Enter an equation"
msg_1 = "Do you even know what numbers are? Stay focused!"
msg_2 = "Yes ... an interesting math operation. You've slept through all classes, haven't you?"
msg_3 = "Yeah... division by zero. Smart move..."
msg_4 = "Do you want to store the result? (y / n):" 
msg_5 = "Do you want to continue calculations? (y / n):"
msg_6 = " ... lazy"
msg_7 = " ... very lazy"
msg_8 = " ... very, very lazy"
msg_9 = "You are"
msg_10 = "Are you sure? It is only one digit! (y / n)"
msg_11 = "Don't be silly! It's just one number! Add to the memory? (y / n)"
msg_12 = "Last chance! Do you really want to embarrass yourself? (y / n)"

msgs = []
msgs.append(msg_0)
msgs.append(msg_1)
msgs.append(msg_2)
msgs.append(msg_3)
msgs.append(msg_4)
msgs.append(msg_5)
msgs.append(msg_6)
msgs.append(msg_7)
msgs.append(msg_8)
msgs.append(msg_9)
msgs.append(msg_10)
msgs.append(msg_11)
msgs.append(msg_12)

result = 0
memory = 0

def is_one_digit(v):
    return ((-10) < v < 10) and v.is_integer()

def check(x, y, oper):
    msg = ""
    new_msg = ""
    if is_one_digit(x) == True and is_one_digit(y) == True:
        msg += msg_6
    if (x == 1 or y == 1) and oper == "*":
        msg += msg_7
    if (x == 0 or y == 0) and (oper == "*" or oper == "+" or oper == "-"):
        msg += msg_8
    if msg != "":
        new_msg = msg_9 + msg
        print(new_msg)

def store_check(answer, result):
    global memory
    print(msg_4)
    memory_answer = input()
    if memory_answer == "y":
        memory = result
    print(msg_5)

while True:
    memory_answer = ""
    calc_answer = ""
    print(msg_0)
    try:
        input_001 = input().split()
        x = input_001[0]
        oper = input_001[1].strip()
        y = input_001[2]
    except IndexError:
        print("You must have 3 inputs")
    else:
        if x == "M":
            x = memory   
        if y == "M":
            y = memory
        x = float(x)
        y = float(y)

        if oper == "+":
            result = x + y
            check(x, y, "+")
            print(result)
            store_check(memory_answer, result)
            calc_answer = input()
            if calc_answer == "n":
                break
        elif oper == "-":
            result = x - y
            check(x, y, "-")
            print(result)
            store_check(memory_answer, result)
            calc_answer = input()
            if calc_answer == "n":
                break
        elif oper == "*":
            result = x * y
            check(x, y, "*")
            print(result)
            store_check(memory_answer, result)
            calc_answer = input()
            if calc_answer == "n":
                break
        elif oper == "/":
            check(x, y, "/")
            if y == 0:
                print(msg_3)
            else:
                result = x / y
                print(result)
                store_check(memory_answer, result)
                calc_answer = input()
                if calc_answer == "n":
                    break
        else:
            print(msg_2)