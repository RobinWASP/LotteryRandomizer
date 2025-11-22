import random

lucky_numbers = []
price = 20 # I'm gonna use this later
games = {
    1: "6/42",
    2: "6/45",
    3: "6/49",
    4: "6/55",
    5: "6/58" 
}

# 6/42, 6/45 and 6/49 has 6 cells
# 6/55 and 6/58 has 4 cells

while True:
    print("Please Enter Numbers from 1-5 Only!")
    user_input = int(input("Please Enter the game you want to play: "))
    bet_amt = int(input("How many times you want to bet?: "))
    
    if(user_input == 1) and (bet_amt <= 6):
        print("NOW IN: 6/42")
        for x in range(bet_amt):
            randomizer = random.sample(range(1, 42 + 1), 6)
            print("Try Betting these: ", randomizer)
            continue
    elif(user_input == 2) and (bet_amt <= 6):
        print("NOW IN: 6/45")
        for x in range(bet_amt):
            randomizer = random.sample(range(1, 45 + 1), 6)
            print("Try Betting these: ", randomizer)
    elif(user_input == 3) and (bet_amt <= 6):
        print("NOW IN: 6/49")
        for x in range(bet_amt):
            randomizer = random.sample(range(1, 49 + 1), 6)
            print("Try Betting these: ", randomizer)
    elif(user_input == 4) and (bet_amt <= 4):
        print("NOW IN: 6/55")
        for x in range(bet_amt):
            randomizer = random.sample(range(1, 55 + 1), 6)
            print("Try Betting these: ", randomizer)
    elif(user_input == 5) and (bet_amt <= 4):
        print("NOW IN: 6/58")
        for x in range(bet_amt):
            randomizer = random.sample(range(1, 58 + 1), 6)
            print("Try Betting these: ", randomizer)
            
    else:
        print("Try Again Either Bet is out of bounds or Mode selection is incorrect")           
        continue
    break
    

        






    # if(user_input <= 5):
    #     if(user_input == 1) and (bet_amt <= 6):
    #         print("NOW IN: 6/42")
    #         for x in range(bet_amt):
    #             randomizer = random.sample(range(1, 42 + 1), 6)
    #             print("Try Betting these: ", randomizer)
    #     elif(user_input == 2)and (bet_amt <= 6):
    #         print("NOW IN: 6/45")
    #         for x in range(bet_amt):
    #             randomizer = random.sample(range(1, 45 + 1), 6)
    #             print("Try Betting these: ", randomizer)
    #     elif(user_input == 3)and (bet_amt <= 6):
    #         print("NOW IN: 6/49")
    #         for x in range(bet_amt):
    #             randomizer = random.sample(range(1, 49 + 1), 6)
    #             print("Try Betting these: ", randomizer)
    #         # Exeception here is that if bet_amt = 4 or < 4 it should accept it here otherwise try again    
    #     elif(user_input == 4) and (bet_amt <= 4):
    #         print("NOW IN: 6/55")
    #         for x in range(bet_amt):
    #             randomizer = random.sample(range(1, 55 + 1), 6)
    #             print("Try Betting these: ", randomizer)
    #     elif(user_input == 5) and (bet_amt <= 4):
    #         print("NOW IN: 6/58")
    #         for x in range(bet_amt):
    #             if(bet_amt <= 4):
    #                 randomizer = random.sample(range(1, 58 + 1), 6)
    #                 print("Try Betting these: ", randomizer)
    #             else:
    #                 print("Bet Too High")
    #     else:
    #         print("Try Again Either Bet is out of bounds or Mode selection is incorrect")

    # else:
    #     print("Choice Error Over or Less, Please Try again")   

    # break   



# FIX THE IF STATEMENT ON 6/55 AND 59 THAT ONLY ACCEPTS LOWER THAN 4 AND 4 AND NOT LOWER THAN 1 FOR BET AMOUNT
# PROBLEM IS THAT IF THE USER ENTERS A HIGHER NUMBER THAN EITHER 4 OR 6 it does not let the user try again # SOLVED!
# NEW PROBLEM: FIX WHY IT DOES NOT LOOP WHEN THE USER ENTERS OVER THE AMOUNT OF BETS, EXAMPLE: 7 <= 6 or 5 <= 4