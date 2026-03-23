import os
import random

# ============== Card & Support Data as functions ==============
RANKS = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']
SUITS = ['♥', '♦', '♣', '♠']

SUPPORTS = [
    {'name': 'Berserk Strike', 'description': '+10 attack bonus', 'type': 'attack', 'value': 10},
    {'name': 'Shield Wall', 'description': '+10 defense bonus', 'type': 'defense', 'value': 10},
    {'name': 'Card Swap', 'description': 'Swap one hand card with top deck', 'type': 'swap', 'value': 0},
    {'name': 'Quick Draw', 'description': 'Draw a card immediately', 'type': 'draw', 'value': 0},
    {'name': 'Power Strike', 'description': '+15 attack bonus', 'type': 'attack', 'value': 15},
    {'name': 'Iron Guard', 'description': '+15 defense bonus', 'type': 'defense', 'value': 15},
]


def card_str(card):
    """Return human-readable string for a card tuple."""
    rank, suit = card
    return f"{rank}{suit}"


def card_value(card):
    """Return blackjack value for rank in a card tuple."""
    rank, _ = card
    if rank in ['J', 'Q', 'K']:
        return 10
    if rank == 'A':
        return 11
    return int(rank)


def create_deck():
    """Construct and shuffle a standard deck as (rank, suit) tuples."""
    deck = [(rank, suit) for rank in RANKS for suit in SUITS]
    random.shuffle(deck)
    return deck


def blackjack_value(cards):
    """Calculate blackjack value of hand, counting aces as 1 or 11 as needed."""
    total = 0
    aces = 0
    for card in cards:
        rank, _ = card
        if rank == 'A':
            aces += 1
            total += 11
        elif rank in ['J', 'Q', 'K']:
            total += 10
        else:
            total += int(rank)
    while total > 21 and aces > 0:
        total -= 10
        aces -= 1
    return total


def get_shop_supports():
    """Select random support card options for shop."""
    return random.sample(SUPPORTS, 3)


def display_shop(supports):
    """Print shop menu for available support cards."""
    print("\n" + "="*50)
    print("SUPPORT SHOP")
    print("="*50)
    for idx, sup in enumerate(supports, 1):
        print(f"[{idx}] {sup['name']} ({sup['type']}): {sup['description']}")
    print("[0] Skip")


def support_activate(state, support, player_hand, dealer_hand, deck):
    """Apply one support card effect to game state and/or hands."""
    sup_type = support['type']
    value = support['value']

    if sup_type == 'attack':
        state['attack_bonus'] += value
        return f"Attack bonus +{value} applied!"
    if sup_type == 'defense':
        state['defense_bonus'] += value
        return f"Defense bonus +{value} applied!"
    if sup_type == 'swap':
        if not player_hand:
            return "No cards to swap."
        idx = None
        while idx is None:
            choice = input(f"Swap which card index (1-{len(player_hand)})? ").strip()
            if choice.isdigit() and 1 <= int(choice) <= len(player_hand):
                idx = int(choice) - 1
            else:
                print("Invalid choice.")
        old_card = player_hand[idx]
        player_hand[idx] = deck.pop()
        return f"Swapped {card_str(old_card)} with {card_str(player_hand[idx])}"
    if sup_type == 'draw':
        if not deck:
            return "No cards left to draw."
        drawn = deck.pop()
        player_hand.append(drawn)
        return f"Drew {card_str(drawn)} into your hand."

    return "No effect."


def clear_screen():
    """Clear terminal output screen for better UI flow."""
    os.system('cls' if os.name == 'nt' else 'clear')


def pause(msg='Press Enter to continue...'):
    """Wait for user input before continuing flow."""
    input(f"\n{msg}")


def init_game_state():
    """Initialize a fresh game state structure with HP, bonuses, and supports."""
    state = {
        'player_hp': 100,
        'enemy_hp': 100,
        'round_num': 1,
        'attack_bonus': 0,
        'defense_bonus': 0,
        'support_deck': random.sample(SUPPORTS, len(SUPPORTS)),
        'support_cards': []
    }
    for _ in range(3):
        if state['support_deck']:
            state['support_cards'].append(state['support_deck'].pop())
    return state


def offer_shop(state):
    """Enable the player to buy one additional support card from shop options."""
    supports = get_shop_supports()
    display_shop(supports)
    choice = input('Choose support card (0 to skip): ').strip()
    if choice.isdigit() and 1 <= int(choice) <= len(supports):
        selected = supports[int(choice) - 1]
        state['support_cards'].append(selected)
        print(f"Acquired: {selected['name']}")
    else:
        print('Skipped shop.')
    pause()


def play_hand(state):
    """Play one blackjack hand and return resulting damage outcome."""
    deck = create_deck()
    player_hand = [deck.pop(), deck.pop()]
    dealer_hand = [deck.pop(), deck.pop()]

    used_supports = []
    while True:
        clear_screen()
        player_value = blackjack_value(player_hand)

        print("\n" + "="*60)
        print(f"Dealer: {card_str(dealer_hand[0])} ?")
        print('Player:', ' '.join(card_str(c) for c in player_hand), f'(Value: {player_value})')

        available = [s for s in state['support_cards'] if s not in used_supports]
        print('Supports:')
        if available:
            for idx, sup in enumerate(available, 1):
                print(f"  {idx}. {sup['name']} ({sup['type']}): {sup['description']}")
        else:
            print('  None')
        print("="*60)

        if player_value == 21:
            print('Blackjack! Instant win.')
            break
        if player_value > 21:
            print('Busted!')
            pause()
            return -1

        action = input('Actions: [h]it [s]tand [u]se support [q]uit: ').strip().lower()
        if action in ['h', 'hit']:
            if not deck:
                print('No cards left to draw.')
                pause()
                continue
            player_hand.append(deck.pop())
            continue
        if action in ['s', 'stand']:
            break
        if action in ['u', 'use'] and state['support_cards']:
            if not available:
                print('No available support cards left this round.')
                pause()
                continue
            for i, sup in enumerate(available, 1):
                print(f"{i}) {sup['name']} ({sup['type']}): {sup['description']}")
            choice = input('Choose support to activate (number): ').strip()
            if choice.isdigit() and 1 <= int(choice) <= len(available):
                sup = available[int(choice) - 1]
                print(support_activate(state, sup, player_hand, dealer_hand, deck))
                # consume the support card permanently
                if sup in state['support_cards']:
                    state['support_cards'].remove(sup)
                used_supports.append(sup)
                pause()
            else:
                print('Invalid choice.')
                pause()
            continue
        if action in ['q', 'quit']:
            print('Retreating.')
            pause()
            return -1

        print('Invalid action.')
        pause()

    while blackjack_value(dealer_hand) < 17 and deck:
        dealer_hand.append(deck.pop())

    player_value = blackjack_value(player_hand)
    dealer_value = blackjack_value(dealer_hand)

    clear_screen()
    print("\n" + "="*60)
    print('Dealer:', ' '.join(card_str(c) for c in dealer_hand), f'(Value: {dealer_value})')
    print('Player:', ' '.join(card_str(c) for c in player_hand), f'(Value: {player_value})')

    if player_value > 21:
        print('Player busted. Lose.')
        pause()
        return -1
    if dealer_value > 21 or player_value > dealer_value:
        print('Player wins the hand!')
        damage = max(5, 10 + player_value - dealer_value + state['attack_bonus'])
        pause()
        return damage
    if player_value == dealer_value:
        print('Push. No damage.')
        pause()
        return 0

    print('Dealer wins the hand.')
    pause()
    return -1


def play_game():
    """Main game loop for repeated rounds until player or enemy is defeated."""
    state = init_game_state()

    while state['player_hp'] > 0 and state['enemy_hp'] > 0:
        if not state['support_deck']:
            # rebuild support deck from not-already-possessed cards first
            remaining_supports = [s for s in SUPPORTS if s not in state['support_cards']]
            if not remaining_supports:
                # if we own all supports, allow reuse by reshuffling all
                remaining_supports = SUPPORTS.copy()
            state['support_deck'] = random.sample(remaining_supports, len(remaining_supports))

        if state['support_deck']:
            drawn = state['support_deck'].pop()
            state['support_cards'].append(drawn)
            print(f"\nNew support drawn: {drawn['name']}")
            pause()

        clear_screen()
        print("\n" + "="*60)
        print('BALACKTRAK')
        print(f"Round {state['round_num']} | Player HP: {state['player_hp']} | Enemy HP: {state['enemy_hp']}")
        print(f"ATK+{state['attack_bonus']} DEF+{state['defense_bonus']} | Supports: {len(state['support_cards'])}")
        print("="*60)
        pause()

        damage = play_hand(state)
        if damage > 0:
            state['enemy_hp'] -= damage
            print(f"You dealt {damage} damage to the enemy!")
        elif damage == 0:
            print('Push: no damage this round.')
        else:
            opp_damage = max(5, 15 + state['attack_bonus'] - state['defense_bonus'])
            state['player_hp'] -= opp_damage
            print(f"Enemy strikes back for {opp_damage} damage!")

        state['round_num'] += 1
        pause()

        if state['enemy_hp'] <= 0 and state['player_hp'] > 0:
            clear_screen()
            print("\n" + "="*60)
            print('✨ Enemy defeated! Prepare for the next wave. ✨')
            offer_shop(state)
            state['enemy_hp'] = 100
            state['player_hp'] = min(100, state['player_hp'] + 20)
            print('Recovered 20 HP before next enemy.')
            pause()

    clear_screen()
    if state['player_hp'] <= 0:
        print('You were defeated. Game over.')
    else:
        print('You survived all waves! Ultimate victory!')


if __name__ == '__main__':
    play_game()
