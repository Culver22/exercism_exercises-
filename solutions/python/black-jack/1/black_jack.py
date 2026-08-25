"""Functions to help play and score a game of blackjack.

How to play blackjack:    https://bicyclecards.com/how-to-play/blackjack/
"Standard" playing cards: https://en.wikipedia.org/wiki/Standard_52-card_deck
"""


def value_of_card(card):
    deck_of_cards = {
        'A': 1,
        'J': 10,
        'Q': 10,
        'K': 10
    }

    if card in deck_of_cards:
        return deck_of_cards[card]

    if 2 <= int(card) <= 10:
        return int(card)

    raise Exception('This card is not in a deck of cards')


def higher_card(card_one, card_two):
    """Determine which card has a higher value in the hand.

    Parameters:
        card_one (str): First card dealt in the hand.  See below for values.
        card_two (str): Second card dealt in the hand. See below for values.

        1.  'J', 'Q', or 'K' (otherwise known as "face cards") = 10
        2.  'A' (ace card) = 1
        3.  '2' - '10' = numerical value.

    Returns:
        str or tuple: The resulting tuple contains both cards if they are of equal value.
    """

    if value_of_card(card_one) < value_of_card(card_two):
        return card_two
    if value_of_card(card_two) < value_of_card(card_one):
        return card_one

    return (card_one, card_two)


def value_of_ace(card_one, card_two):

    if card_one == "A":
        value_one = 11
    else:
        value_one = value_of_card(card_one)

    if card_two == "A":
        value_two = 11
    else:
        value_two = value_of_card(card_two)

    if value_one + value_two + 11 > 21:
        return 1

    return 11



def is_blackjack(card_one, card_two):
    total = 0

    if card_one == "A":
        total += 11
    else:
        total += value_of_card(card_one)

    if card_two == "A":
        total += 11
    else:
        total += value_of_card(card_two)

    return total == 21
    


def can_split_pairs(card_one, card_two):
    """Determine if a player can split their hand into two hands.

    Parameters:
        card_one (str): First card in the hand.
        card_two (str): Second card in the hand.

   Returns:
        bool: Can the hand be split into two pairs? (i.e. cards are of the same value).
    """

    return value_of_card(card_one) == value_of_card(card_two)


def can_double_down(card_one, card_two):
    """Determine if a blackjack player can place a double down bet.

    Parameters:
        card_one (str): First card in the hand.
        card_two (str): Second card in the hand.

    Returns:
        bool: Can the hand can be doubled down? (i.e. totals 9, 10 or 11 points).
    """

    total = value_of_card(card_one) + value_of_card(card_two)

    return total == 9 or total == 10 or total == 11
