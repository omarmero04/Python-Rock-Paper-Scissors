while True:
 print("_________Welcome to our Rock Siccor Paper game_________\n")
 print("Before we start the user enter one of these choices\n")
 print("1-rock\t2-paper\t3-siccor\n")
 round=int(input("enter the number of the rounds you want "))
 print("________________________________________")
 pr1 = 0 
 pr2 = 0
 tot_round=round
 while round > 0 :
    num1 = input("player(1) enter your choice ").lower()
    num2 = input("player(2) enter your choice ").lower()
    
    if num1 not in ["rock", "paper", "siccor"] or num2 not in ["rock", "paper", "siccor"]:
     print("please enter a valid choice\a")
     continue


    if num1 == num2:
        print("thats a draw")

    elif num1 == "rock" and num2 == "siccor" or num1 == "paper" and num2 == "rock" or num1 == "siccor" and num2 == "paper":
      print("player 1 won\n")
      pr1 = pr1 + 1
    else:
     print("player 2 won\n")
     pr2 = pr2 + 1

    round-=1
 print("======================================")
 print(f"After the end of the {tot_round} rounds\n")
 print(f"Score of player 1 = {pr1} \n")
 print(f"Score of player 2 = {pr2} \n")
 if pr1 > pr2:
  print("player 1 won the game\n")
 elif pr1 < pr2 :
  print("player 2 won the game\n")
 else:
  print("player 1 and player 2 at the end of the game")
 print("======================================")
 check=int(input("play a rematch for yes press 1 no press 0 ? "))
 if check == 0:
  print("see you later")
  break 