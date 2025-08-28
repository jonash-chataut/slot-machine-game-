import random


MAX_LINES = 3
MIN_BET = 10
MAX_BET = 1000

ROWS = 3
COLS = 3

symbol_count = {
    "A": 2,
    "B":4,
    "C":6,
    "D":8
}

symbol_values = {
    "A":5,
    "B":4,
    "C":3,
    "D":2
}

def check_winnings(columns,lines,bet,values):
    winnings=0
    win_lines = []
    for line in range(lines):
        symbol = columns[0][line]
        for column in columns:
            symbol_to_check = column[line]
            if symbol != symbol_to_check:
                break
        else:
            winnings+=values[symbol]*bet
            win_lines.append(line+1)
    return winnings,win_lines


def get_slot_machine_spin(rows,cols,symbols):
    all_symbol = []
    for symbol,symbol_count in symbols.items(): #to get all the symbols as per there no. mentioned like A,A,B,B,B,B,.....
        for _ in range(symbol_count): # _ is a anonymous variable to loop through something
            all_symbol.append(symbol)
    
    current_symbols=all_symbol[:]
    columns = []
    for _ in range(cols):
        column = []
        for _ in range(rows):
            value = random.choice(current_symbols)
            current_symbols.remove(value)
            column.append(value)

        columns.append(column)
    return columns

# since the columns are stored in the row way so need to transpose to make it better output
def print_slot_machine(columns):
    for row in range(len(columns[0])):
        for i,column in enumerate(columns):
            if i!=len(columns)-1:
                print(column[row],end=" | ")
            else:
                print(column[row],end="")
        print() #for newline


def deposit():
    while True:
        amount = input("What amount would like to deposite? $")
        if amount.isdigit(): #to check is the amount entered is digit or not
            amount=int(amount)
            if amount > 0:
                break
            else:
                print("Not valid amount!!!")
        else:
            print("Enter a valid amounnt in number")
    return amount

def get_no_of_lines():
    while True:
        lines = input(f"Enter the number of lines to bet on (1 - {MAX_LINES}) -> ")
        if lines.isdigit(): #to check is the amount entered is digit or not
            lines=int(lines)
            if 1<= lines<=MAX_LINES:
                break
            else:
                print("Not valid no. of lines!!!")
        else:
            print("Enter in number")
    return lines

def get_bet():
    while True:
        amount = input("What amount would like to bet on each line? $")
        if amount.isdigit(): #to check is the amount entered is digit or not
            amount=int(amount)
            if MIN_BET<=amount<=MAX_BET:
                break
            else:
                print(f"Amount not in between {MIN_BET} - {MAX_BET}")
        else:
            print("Enter a valid amounnt in number")
        
    return amount

def spin(balance):
    lines = get_no_of_lines()
    while True:
        bet = get_bet()
        total_bet = bet*lines

        if total_bet>balance:
            print(f"You do not have enough to bet that amount! Your current balance is: ${balance}")
        else:
            break
    print(f"You are betting ${bet} on {lines} lines. Your total bet amount is: ${total_bet}")

    slots = get_slot_machine_spin(ROWS,COLS,symbol_count)
    print_slot_machine(slots)
    win_amount,win_lines = check_winnings(slots,lines,bet,symbol_values)
    print(f"You won ${win_amount}.")
    print(f"You won on lines -> ", *win_lines)
    return win_amount-total_bet

def main():
    balance = deposit()
    while True:
        print(f"Your current balance is ${balance}")
        ans = input("Press enter to play (q to quit)")
        if ans == "q":
            break
        balance += spin(balance)

    print(f"You are left with ${balance}")




main()