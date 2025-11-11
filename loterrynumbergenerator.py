import random

lucky_numbers = [] # this act like a single ticket
price = 20

# 6/42, 6/45 and 6/49 has 6 cells
# 6/55 and 6/58 has 4 cells
modes = ["1. 6/42","2. 6/45","3. 6/49","4. 6/55","5. 6/58"]
print("Please Select Amongst the modes here" , modes)

choice_dict = {
    1: "6/42",
    2: "6/45",
    3: "6/49",
    4: "6/55",
    5: "6/58" 
}

user_input = int(input("Select (1-5) to play what game: "))
bet_amt = int(input("How many times you want to bet?: "))

while True:
    user_input = int(input("Select (1-5) to play what game: "))
    bet_amt = int(input("How many times you want to bet?: "))
    
    if(user_input == 1):
        print("NOW IN: 6/42")
        while (len(lucky_numbers) < 6): # while the length of the lucky numbers var is zero keep looping
            for x in range(bet_amt):    # the range (Start, Stop, Step) the Step has no correlation with , "bet_amt" variable, so 6 is strict here
                if(bet_amt <= 6):
                    number_sets = random.sample(range(1,42 + 1), 6)  # 1 ticket requires strictly 6 numbers, But the question is, what if the player wants to bet 6 times? E.g. Bet 1: 6 numbers, Bet 2: 6 numbers, and so on.....
                    print("Try betting these sets",number_sets)         
                else:
                    print("Try Again, Bet amount too high")
            break        
    elif(user_input == 2):
        print("NOW IN: 6/45")
        while (len(lucky_numbers) < 6): 
            for x in range(bet_amt):
                if(bet_amt <= 6):
                    number_sets = random.sample(range(1,45 + 1), 6)  
                    print("Try betting these sets",number_sets)
                else:
                    print("Try Again, Bet amount too high")
            break
    elif(user_input == 3):
        print("NOW IN: 6/49")
        while (len(lucky_numbers) < 6): 
            for x in range(bet_amt):
                if(bet_amt <= 6):    
                    number_sets = random.sample(range(1,49 + 1), 6)  
                    print("Try betting these sets",number_sets)
                else:
                    print("Try Again, Bet amount too high")
            break
    elif(user_input == 4):
        print("NOW IN: 6/55")
        while (len(lucky_numbers) < 6): 
            for x in range(bet_amt):    
                if(bet_amt <= 4):
                    number_sets = random.sample(range(1,55 + 1), 6)  
                    print("Try betting these sets",number_sets)
                else:
                    print("Please Try Again")
            break
    elif(user_input == 5):
        print("NOW IN: 6/58")
        while (len(lucky_numbers) < 6): 
            for x in range(bet_amt):    
                if(bet_amt <= 4):
                    number_sets = random.sample(range(1,59 + 1), 6) 
                else:
                    print("Please Try Again")
            break
    else:
        print("Please TRY AGAIN")



    print("You'll be paying: ", bet_amt * price)
    break

# Verion 1 ALL IN ONE IF STATEMENT (PROJECTED - WIP)
# cells = 0
# user_input = input("Please Enter Lottery Mode: ")
# if(user_input == "6/42") or (user_input == "6/45") or (user_input == "6/49"):
#     while (len(lucky_numbers) < 6): # while the length of the lucky numbers var is zero keep looping
#         cell_amt = int(input("How Many times you want to bet? "))
#         if(cell_amt == 6):
#             number_sets = random.sample(range(1,49 + 1), cell_amt)
#             lucky_numbers.extend(number_sets)

#             if(len(lucky_numbers) == 6):
#                 print("Try Betting these: ", lucky_numbers)
#                 break
#         else:
#             print("Incorrect Cell amount, Over or Less Entered!")
# else:
#     print("Invalid Input")
  

# Version 1a




   # if(len(lucky_numbers) == 6):
            #     print("Try Betting these: ", lucky_numbers)
            # # print("You'll Be paying", bet_amt * price)
            #     break
            







# def SixFourTwo(): #6/42
#     
# for x in range(6):

    # for x in number_sets:
    #     lucky_numbers = x
    #     if(len(lucky_numbers) == 6):
    #         print("Your 6/49 Code is: ", lucky_numbers)
            
    #     else:
    #         print("NO LUCKY NUMBERS YET")  

# if(len(lucky_numbers) == 6):
#             print(lucky_numbers)
#         else:
#             print("NOT FULL")