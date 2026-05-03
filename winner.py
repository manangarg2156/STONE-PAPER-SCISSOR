def decide_winner(user, computer):
    if user == computer:
        return "Draw"
    
    if (user == "stone" and computer == "scissors") or \
       (user == "paper" and computer == "stone") or \
       (user == "scissors" and computer == "paper"):
        return "User"
    
    return "Computer"