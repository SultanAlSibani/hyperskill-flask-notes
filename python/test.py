counter_incorrect = 0
counter_correct = 0
did_lose = False
scores = input().split()
for char in range(len(scores)):
    if scores[char] == "I":
        counter_incorrect = counter_incorrect + 1
        if counter_incorrect == 3:
            print(f"Game over\n{counter_correct}")
            did_lose = True
            break
    else:
        counter_correct = counter_correct + 1

if did_lose == False:
    print(f"You won\n{counter_correct}")
        