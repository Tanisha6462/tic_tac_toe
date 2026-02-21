def display(test_board):
    row1 = test_board[1:4]
    row2 = test_board[4:7]
    row3 = test_board[7:]
    print(row1)
    print(row2)
    print(row3)


def player1_move(test_board):
    position = "WRONG"
    while position not in range(1,11):
        position = int(input("Player1 Enter your move: "))

        if position not in range(1,11):
            print("Your move is out of range.Please try again")
        
        if position in range(1,11):
            if test_board[position] == " ":
                test_board[position] = 'O'
                break
            else:
                position = "WRONG"
                print("This place is already occupied please try another move")
    
    display(test_board)


def player2_move(test_board):
    position = "WRONG"
    while position not in range(1, 11):
        position = int(input("Player2 Enter your move: "))

        if position not in range(1, 11):
            print("Your move is out of range.Please try again")

        if position in range(1, 10):
            if test_board[position] == " ":
                test_board[position] = 'X'
                break
            else:
                position = "WRONG"
                print("This place is already occupied please try another move")

    display(test_board)

def result(test_board):
    if (test_board[1] == 'O' and test_board[2] == 'O' and test_board[3] == 'O') or (test_board[4] == 'O' and test_board[5] == 'O' and test_board[6] == 'O') or (test_board[7] == 'O' and test_board[8] == 'O' and test_board[9] == 'O') or (test_board[1] == 'O' and test_board[5] == 'O' and test_board[9] == 'O') or (test_board[3] == 'O' and test_board[5] == 'O' and test_board[7] == 'O') or (test_board[1] == 'O' and test_board[4] == 'O' and test_board[7] == 'O') or (test_board[3] == 'O' and test_board[6] == 'O' and test_board[9] == 'O'):
        return True

    if (test_board[1] == 'X' and test_board[2] == 'X' and test_board[3] == 'X') or (test_board[4] == 'X' and test_board[5] == 'X' and test_board[6] == 'X') or (test_board[7] == 'X' and test_board[8] == 'X' and test_board[9] == 'X') or (test_board[1] == 'X' and test_board[5] == 'X' and test_board[9] == 'X') or (test_board[3] == 'X' and test_board[5] == 'X' and test_board[7] == 'X') or (test_board[1] == 'X' and test_board[4] == 'X' and test_board[7] == 'X') or (test_board[3] == 'X' and test_board[6] == 'X' and test_board[9] == 'X'):
        return True
    
    return False

def play_again():
    play = "NO"

    while play not in ['Y' , 'N']:
        play = input("Do you want to play again(Y or N): ")
        if play == 'Y':
            return True
        elif play == 'N':
            return False
        else:
            pass

def main():
    test_board = ['#', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ']
    display(test_board)
    win = False
    play = True

    while win == False:
        player1_move(test_board)
        # display(test_board)
        win = result(test_board)
        if win == True:
            print("Player1 wins")
            test_board = ['#', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ']
            play = play_again()
            if play == False:
                break
            
            

        player2_move(test_board)
        display(test_board)
        win = result(test_board)
        if win == True:
            print("Player2 wins")
            test_board = ['#', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ']
            play = play_again()
            if play == False:
                break
            
            
    print("Thanks for playing")
    

main()







