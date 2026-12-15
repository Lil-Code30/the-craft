Abstraction Practice
Let's work on a prototype card game that will eventually be added to Age of Dragons.

Assignment
Finish the DeckOfCards class. The SUITS and RANKS of each card have been provided for you as class variables. You won't need to modify them, but you will need to use them.

Complete the constructor:

Fill the empty cards list by calling the create_deck method within the constructor.

Complete the create_deck(self) -> None method:

Create a (Rank, Suit) tuple for each combination of the 52 cards in the deck and append them to the cards list.

Append all ranks of Hearts first, then Diamonds, Clubs, and Spades. Within each suit, use the provided rank order from Ace to King.

Complete the shuffle_deck(self) -> None method:

Use the random.shuffle() function (available from the random package) to shuffle the cards in the deck.

Complete the deal_card(self) -> Card | None method:

.pop() the first card off the top of the deck (top of the deck is the end of the list) and return it. If there are no cards left in the deck the method should instead return None.

In Python, it's a common convention to write constant values in ALL_CAPS.
