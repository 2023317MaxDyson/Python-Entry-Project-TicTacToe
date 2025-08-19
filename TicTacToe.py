from random import randrange


def display_board(board): 
    # The function accepts one parameter containing the board's current status
    # and prints it out to the console.
    for row in range(3):
        print("+-------" * 3 + "+")
        print("|       " * 3 + "|")
        for column in range(3):
            print("| " + " " +  board[row][column] + "    "   , end="")
        print("|")
        print("|       " * 3 + "|")
    print("+-------" * 3 + "+")



def enter_move(board): 
    # The function accepts the board's current status, asks the user about their move, 
    # checks the input, and updates the board according to the user's decision
        sign = "O"
        while True:
           try:
               players_move = int(input("Enter your move:"))
               if players_move > 0 and players_move < 10:
                  row = (players_move - 1) // 3
                  column = (players_move - 1) % 3
               free_fields = make_list_of_free_fields(board)
               if (row, column) in free_fields:
                     board[row][column] = sign 
                     display_board(board)
                     break
               else:
                    print("The square is already taken. Please try again.")
          
           except (ValueError, UnboundLocalError):
                 print("Invalid input. Please enter a number between 1 and 9.")
        
                  

def make_list_of_free_fields(board):  
     # The function browses the board and builds a list of all the free squares; 
     # the list consists of tuples, while each tuple is a pair of row and column numbers.
     
     free_fields = []
     for row in range(3):
            for column in range(3):
                if board[row][column] not in ['X','O']:
                    free_fields.append((row,column))
     return(free_fields)
     

def victory_for(board, sign):
    # The function analyzes the board's status in order to check if 
    # the player using 'O's or 'X's has won the game


      # Check rows
      for row in board:
         if row[0] == sign and row[1] == sign and row[2] == sign:
            return True 
      

    
     #Check columns
      for column in range(3):
         if board[0][column] == sign and board[1][column] == sign and board[2][column]== sign:
            return True
             
       
   #Check diagonals
      if board[0][0] == sign and board[1][1] == sign and board[2][2] == sign:
            return True
             
      if board[0][2] == sign and board[1][1] == sign and board[2][0] == sign:
            return True
      return False
        
  
     
     

def draw_move(board):
    # The function draws the computer's move and updates the board.
      sign = "X"
      while True:
         for computers_move in range(1):
             computers_move = randrange(10)
             print(computers_move)
         if computers_move > 0 and computers_move < 10:
            row = (computers_move - 1) // 3
            column = (computers_move - 1) % 3
            free_fields = make_list_of_free_fields(board)
            if (row, column) in free_fields:
                board[row][column] = sign 
                break
        

# X is placed in the middle of the board before the game starts

board = [["1","2","3"], 
         ["4","X","6"],     
         ["7","8","9"],
         ]
 
display_board(board)

while True:
   
    enter_move(board)
    if victory_for(board, "O"):
        print("You won!")
        break
    
    draw_move(board)
    display_board(board)
    if victory_for(board, "X"):
            print("The Computer won! Game over!!")
            break
            
    # Check draws
    if not victory_for(board, "O") and not victory_for(board, "X"):      
        if len(make_list_of_free_fields(board)) == 0:
            print("It's a draw!")
            break 

   
