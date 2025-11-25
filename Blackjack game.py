logo = r"""
                              
| |   | |          | |  (_)          | |   
| |__ | | __ _  ___| | ___  __ _  ___| | __
| '_ \| |/ _` |/ __| |/ / |/ _` |/ __| |/ /
| |_) | | (_| | (__|   <| | (_| | (__|   < 
|_.__/|_|\__,_|\___|_|\_\ |\__,_|\___|_|\__
                       _/ |                
                      |__/           

"""
print(logo)
def card_to_symbol(value):
    
    if value == 11:
        rank = "A"
    elif value == 10:
        rank = random.choice(["10", "J", "Q", "K"])
    else:
        rank = str(value)

    suit = random.choice(["♠", "♥", "♦", "♣"])
    return rank + suit


def format_hand(cards):
    
    return ' '.join(card_to_symbol(c) for c in cards)
import random

def play_game():
    def deal_card():
        cards=[11,2,3,4,5,6,7,8,9,10,10,10,10]
        card= random.choice(cards)
        return card

    player_cards=[deal_card(), deal_card()]
    dealers_cards=[deal_card(), deal_card()]



    def calculate_total(cards):
        score = sum(cards)
        if score > 21 and 11 in cards:
            score-=10


        if score ==21 and len(cards)==2:
            return 0
        return score

    print(f"Your cards: {format_hand(player_cards)}. Current score: {calculate_total(player_cards)} \n")
    print(f"Dealer's first card is {card_to_symbol(dealers_cards[0])}\n")

    if calculate_total(player_cards)==0:
        print("Blackjack! You hit 21 on the first two cards.\n")
        print(f"Dealer's full hand: {dealers_cards}, score: {calculate_total(dealers_cards)}\n")
        return  # stop game here
    if calculate_total(dealers_cards) == 0:
        print("Dealer has Blackjack! You lose.\n")
        print(f"Dealer's full hand: {dealers_cards}, score: {0}\n")
        return

    while True:
            another = input("Type ‘y’ to get another card, type ‘n’ to pass: ")
            if another=="y":
                player_cards.append(deal_card())
                print(f"\nYour cards: {format_hand(player_cards)}. Current score: {calculate_total(player_cards)}\n")
                print(f"Dealer's first card is {card_to_symbol(dealers_cards[0])}\n")
                if calculate_total(player_cards) == 21:
                    print("You hit 21! Your turn ends.")
                    break
            if calculate_total(player_cards) > 21:
                break

            if another=="n":
                break

    while calculate_total(dealers_cards) <17:
        dealers_cards.append(deal_card())
    player_score=calculate_total(player_cards)
    dealer_score=calculate_total(dealers_cards)
    def compare():


        if player_score>21:
            print("You busted. Dealer wins.\n")
        elif dealer_score> 21:
            print("Dealer busts. You win!\n")
        elif player_score== 21:
            print("You win!\n")
        elif dealer_score==21:
            print("You lose!\n")
        elif player_score > dealer_score:
            print("You win!\n")
        elif dealer_score > player_score:
            print("You lose!\n")
        else:
            print("It's a draw!\n")

    compare()
    print(f"Your final hand: {format_hand(player_cards)}, final score: {player_score}\n")

    print(f"Dealer's final hand: {card_to_symbol(dealers_cards)}, final score: {dealer_score}\n")
play_game()





