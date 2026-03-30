#Noor Fatima 22i-2610 SE-B
import chess
import math
import os
import time

#This function is used calculate the score of the state of the board.
#White Color has positive score the more positive the better.
#Black Color has negative score the negative the better.
def ScoreCalculation(chessBoard):
    score = 0
    for eachposition in range(64):
        piece = getPieceAtSquarePosition(eachposition, chessBoard)
        if piece:
            PieceType = getPieceType(piece)
            if piece.color:
                score += ValueOfEachTypeOfChessPiece(PieceType)
            else:
                score -= ValueOfEachTypeOfChessPiece(PieceType)
    
    return score

#Maximizer function used by the maximizing player (white) who wants to maximize the score. 
#If a move is better, it updates the maximum score and performs alpha beta pruning.
def MaximizerFunctionValues(max_score, MoveScore, alphaValue, betaValue):
    isPruned = False
    assignOptimalMove = False
    if max_score < MoveScore:
        max_score = MoveScore
        assignOptimalMove = True
        
    if MoveScore > alphaValue:
        alphaValue = MoveScore
       

    if betaValue <= alphaValue:
        isPruned = True
    
    return max_score, alphaValue, isPruned, assignOptimalMove 

#Minimizer function used by the minimizing player (black) who wants to minimize the score. 
#If a move is better, it updates the minimum score and performs alpha beta pruning.
def MinimizerFunctionValues(min_score, MoveScore, alphaValue, betaValue):
    isPruned = False
    assignOptimalMove = False
    if min_score > MoveScore:
        min_score = MoveScore
        assignOptimalMove = True
        
    if MoveScore < betaValue:
        betaValue = MoveScore
       
    if betaValue <= alphaValue:
        isPruned = True
    
    return min_score, betaValue, isPruned, assignOptimalMove 

#This function performs min max algorithm to identify the most optimal move for the computer.
#It uses alpha beta pruning to reduce the number of nodes to be evaluated.
def MinMax(chessBoard, Type ,alphaValue, betaValue, depthValue):
    LegalMoves = chessBoard.legal_moves
    optimalMove = None

    if chessBoard.is_game_over():
        return ScoreCalculation(chessBoard), None

    if depthValue == 0:
        return ScoreCalculation(chessBoard), None
    
    if Type == "max":
        max_score = -math.inf
        for eachLegalMove in LegalMoves:
            chessBoard.push(eachLegalMove)
            MoveScore, Move = MinMax(chessBoard, "min" ,alphaValue, betaValue, depthValue - 1)
            chessBoard.pop()
        
            max_score, alphaValue, isPruned, assignOptimalMove = MaximizerFunctionValues(max_score, MoveScore, alphaValue, betaValue)

            if assignOptimalMove:
                optimalMove = eachLegalMove
            
            if isPruned:
                break

        return max_score, optimalMove

    if Type == "min":
        min_score = math.inf
        for eachLegalMove in LegalMoves:
            chessBoard.push(eachLegalMove)
            MoveScore, Move = MinMax(chessBoard, "max" ,alphaValue, betaValue, depthValue - 1)
            chessBoard.pop()

            min_score, betaValue, isPruned, assignOptimalMove = MinimizerFunctionValues(min_score, MoveScore, alphaValue, betaValue)

            if assignOptimalMove:
                optimalMove = eachLegalMove
            
            if isPruned:
                break

        return min_score, optimalMove


#This function returns the value of the specific chess piece being passed as the parameter.
def ValueOfEachTypeOfChessPiece(chessPieceType):
    if(chessPieceType == 1):#Pawn
        value = 1
    elif(chessPieceType == 2):#Knight
        value = 3
    elif(chessPieceType == 3):#Bishop
        value = 3
    elif(chessPieceType == 4):#Rook
        value = 5
    elif(chessPieceType == 5):#Queen
        value = 9
    elif(chessPieceType == 6):#King
        value = 0
    else:
        value = -1

    return value

#This function returns the piece at a particular postion on the chess board.
def getPieceAtSquarePosition(position, chessBoard):
    return chessBoard.piece_at(position)

#This function returns the type of the piece being passed.
def getPieceType(piece):
    if piece is None:
        return None
    
    return piece.piece_type

#This function is used to print the chess board.
def DisplayBoard(chessBoard):
    #unicode is used to print proper symbols.
    horizontalMarkings = "  a b c d e f g h"

    boardString = chessBoard.unicode().splitlines()
    i = 8
    
    for row in boardString:
        print(f"{i} {row}")
        i -= 1

    print(horizontalMarkings)

#This function verifies whether the move entered by the player is legal or not.
def LegalMove(chessBoard, move):
    isLegal = False
    for moves in chessBoard.legal_moves:
        if chess.Move.from_uci(move) == moves:
            isLegal = True
    
    return isLegal

#This function is used to print the results of the game.
def PrintResults(chessBoard, PlayerWhiteMoves, PlayerBlackMoves):
    isCheckMate = chessBoard.is_checkmate()
    isStaleMate = chessBoard.is_stalemate()

    if isCheckMate:
        if chessBoard.turn:
           print("Checkmate! Player Black Won!")
        else:
           print("Checkmate! Player White Won!")
    elif isStaleMate:
        print("Stalemate! It's a draw.")

    print(f"White Player Moves :")
    for move in PlayerWhiteMoves:
        print(f"{move}  " )
    
    print("\n")
    
    print(f"Black Player Moves :")
    for move in PlayerBlackMoves:
        print(f"{move}  " )
    
    print("\n")

#This function verifies whether the move entered by the player is in the correct format or not.
def isMoveInCorrectFormat(move):
    rows = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h']
    columns = ['1', '2', '3', '4', '5', '6', '7', '8']
    
    if len(move) != 4:
        return False

    if move[0] not in rows:
        return False
    
    if move[1] not in columns:
        return False

    if move[2] not in rows:
        return False
    
    if move[3] not in columns:
       return False
    
    return True
    
#This function is for the Gameplay when player chooses to be white.
def chessGamePlay_ComputerIsBlack(chessBoard):
    PlayerWhiteMoves = []
    PlayerBlackMoves = []

    while True:
        if chessBoard.turn:#Turn of Player with white color
            
            print(f"White Player Turn:")
            DisplayBoard(chessBoard)
            print("\n")
            
            move = input("Enter the Move: (Use the format e2e4 where e2 is the current position while e4 is the new position) ")
           
            while not isMoveInCorrectFormat(move):
                print("Invalid Format of Move!")
                move = input("Enter the Move: (Use the format e2e4 where e2 is the current position while e4 is the new position) ")

            while not LegalMove(chessBoard, move):
                print("Not a Legal Move!")
                move = input("Enter the Move: (Use the format e2e4 where e2 is the current position while e4 is the new position) ")
                while not isMoveInCorrectFormat(move):
                    print("Invalid Format of Move!")
                    move = input("Enter the Move: (Use the format e2e4 where e2 is the current position while e4 is the new position) ")


            chessBoard.push(chess.Move.from_uci(move))
            
            DisplayBoard(chessBoard)
            print("\n")

            PlayerWhiteMoves.append(move)
            print(f"White Player Moves :")
            for move in PlayerWhiteMoves:
                print(f"{move}  " )
            
            print("\n")            

            time.sleep(2)
            os.system('cls')
        else:
            print(f"Black Player Turn:")
            
            score, move = MinMax(chessBoard, "min", -math.inf, math.inf, 3)
            if move != None:
                chessBoard.push(move)
                
                DisplayBoard(chessBoard)
                print("\n")

                PlayerBlackMoves.append(str(move))
                print(f"Black Player Moves :")
                for move in PlayerBlackMoves:
                    print(f"{move} " )
                
                print("\n") 

            else:
                print("No valid moves avaliable for the Computer - Black Player")
        
            time.sleep(2)
            os.system('cls')
        
        if chessBoard.is_game_over():
            break
    
    PrintResults(chessBoard, PlayerWhiteMoves, PlayerBlackMoves)

#This function is for the Gameplay when player chooses to be black.
def chessGamePlay_ComputerIsWhite(chessBoard):
    PlayerWhiteMoves = []
    PlayerBlackMoves = []

    while True:
        if chessBoard.turn:#Turn of Player with White Color
            print(f"Black Player Turn:")
            
            score, move = MinMax(chessBoard, "max", -math.inf, math.inf, 3)
            if move != None:
                chessBoard.push(move)
                
                DisplayBoard(chessBoard)
                print("\n")

                PlayerWhiteMoves.append(str(move))
                print(f"Black Player Moves :")
                for move in PlayerWhiteMoves:
                    print(f"{move} " )
                
                print("\n") 

            else:
                print("No valid moves avaliable for the Computer - White Player")
            
            time.sleep(2)
            os.system('cls')
        else:
            print(f"Black Player Turn:")
            DisplayBoard(chessBoard)
            print("\n")
            
            
            move = input("Enter the Move: (Use the format e2e4 where e2 is the current position while e4 is the new position) ")
            
            while not isMoveInCorrectFormat(move):
                print("Invalid Format of Move!")
                move = input("Enter the Move: (Use the format e2e4 where e2 is the current position while e4 is the new position) ")

            while not LegalMove(chessBoard, move):
                print("Not a Legal Move!")
                move = input("Enter the Move: (Use the format e2e4 where e2 is the current position while e4 is the new position) ")
                while not isMoveInCorrectFormat(move):
                    print("Invalid Format of Move!")
                    move = input("Enter the Move: (Use the format e2e4 where e2 is the current position while e4 is the new position) ")


            chessBoard.push(chess.Move.from_uci(move))
            
            DisplayBoard(chessBoard)
            print("\n")

            PlayerBlackMoves.append(move)
            print(f"White Player Moves :")
            for move in PlayerBlackMoves:
                print(f"{move}  " )
            
            print("\n")       

            time.sleep(2)
            os.system('cls')     
        
        if chessBoard.is_game_over():
            break
    
    PrintResults(chessBoard, PlayerWhiteMoves, PlayerBlackMoves)


def main():
    chessBoard = chess.Board()
    while True:
        color = input("Which color would you want to choose? (Use w for White Player, b for Black Player and q for  q  Quit) ")

        while color != "w" and color != "b" and color != "W" and color != "B" and color != "Q" and color != "q":
            print("Invalid Input")
            color = input("Which color would you want to choose? (Use w for White Player, b for Black Player and q for Quit) ")
        
        if color == "w" or color == "W":
            chessGamePlay_ComputerIsBlack(chessBoard)
        elif color == "b" or color == "B":
            chessGamePlay_ComputerIsWhite(chessBoard)

        if color == "Q" or color == "q":
            print("Quitting")
            break
    

if __name__ == "__main__":
    main()