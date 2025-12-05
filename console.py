import random
tries = 5
wordlist = ["WORLD", "JIFFY", "CRAZY", "ZONKS", "BLINK",
            "BELLY", "EMPTY", "FLESH", "FLARE", "FLAKE",
            "FRUIT", "GRASS", "HEROS", "HORSE", "IGLOO",
            "IMAGE", "KICKS", "KNEAD", "KNOWN","LACKS",
            "LACES", "LEMON", "MATCH", "MAYBE", "MOVIE",
            "NIGHT", "NOISE", "NORTH", "OTTER", "OWNER",
            "ORGAN" , "ORGAN", "PEACE", "PENNY", "PORCH",
            "RAZOR", "RHYME", "SATIN", "SENSE", "SHAKE",
            "SHELL", "TEARS", "TEETH", "THEFT", "TOUCH",
            "TRAIN", "VALUT", "VIDEO", "VIPER", "WHEAT",
            "WHIRL", "ZEBRA"]
choice = wordlist[random.randrange(0, (len(wordlist)))]
word = []
for i in choice:
    word.append(i)
    
alph = {'A': "_", 'B': "_", 'C': "_", 'D': "_", 'E': "_",
        'F': "_", 'G': "_", 'H': "_", 'I': "_", 'J': "_",
        'K': "_", 'L': "_", 'M': "_", 'N': "_", 'O': "_",
        'P': "_", 'Q': "_", 'R': "_", 'S': "_", 'T': "_",
        'U': "_", 'V': "_" , "W" : "_", 'X': "_", 'Y': "_",
        'Z': "_", }

def alphebet():
    inp = input()
    print("----------------------------------------------")
    for key, value in alph.items():
        print(key,  " | ", value)
    inp = input("Type \" q \" to go back to the game.")
    if inp == "q":
        return

#print(word)
num = 0
score = 0
board = []

#do color changes, use https://en.wikipedia.org/wiki/ANSI_escape_code
RED = '\033[91m'
GREEN = '\033[32m'
END = '\033[0m'
YELLOW_BG = '\033[43m'
YELLOW = '\033[33m'
GREEN_BG = '\033[44m'
BLUE = '\033[44m\033[2J' #keeps it blue
BLACK = '\033[30m'



print("Type a 5 letter word in ALL CAPS.")
print("GREEN means the letter is correct, YELLOW means the letter is in the wrong position, RED means the letter isn't in the word.")
print("Type \"?\" to get a list of the alphebet")
print("----------------------------------------------")
while tries != 0 and score != 5:
    #clear the score, board, and list index of word
    num = 0
    score = 0
    
    print("Tries left:", tries)
    print("----------------------------------------------")
    guess = input()
    tries -= 1
    
    #loop though guess and change the board
    if guess == "?":
        alphebet()     
    if len(guess) != 5:
        print("That word is not 5 letters")
        tries += 1
        
    else:
        for letter in guess:
            if letter == word[num]:
                board.append(letter)
                score += 1
                alph[letter] = "O"
            elif letter in choice:
                board.append(letter)
                alph[letter] = "/"
            else:
                board.append(letter)
                alph[letter] = "X"
            num += 1
            
        for i in range(len(board)):
            if board[i] in word:
                if board[i] == word[i]:
                    print(GREEN+board[i]+END, end = "")
                else:
                    print(YELLOW+board[i]+END, end = "")
            elif board[i] != word:
                print(RED+board[i]+END, end = "")
            
        #print(board)
        #print(score)
        board.clear()
    print()
    

if score == 5:
    print(YELLOW_BG+ BLACK+"----------------------------------------------")
    print(YELLOW_BG+ BLACK+"YOU GUESSED RIGHT! THE WORD WAS", choice)
else:
    print(RED+"----------------------------------------------")
    print(RED+ "YOU LOST")
        
        
        
