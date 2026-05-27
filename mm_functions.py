"""CSC108H1: Fall 2025 -- Assignment 1: Mystery Message Functions

Instructions (READ THIS FIRST!)
===============================

Make sure that the files a1_checker.py, a1_pyta.json, checker_generic.py
and mystery_message_game.py are in the same folder as this file
(mm_functions.py).

Copyright and Usage Information
===============================

This code is provided solely for the personal and private use of students 
taking the CSC108H1 course at the University of Toronto. Copying for purposes 
other than this use is expressly prohibited. All forms of distribution of 
this code, whether as given or with any changes, are expressly prohibited.

All of the files in this directory and all subdirectories are:
Copyright (c) 2025 CSC108H1 Teaching Team
"""

# points earned on each occurrence of a correctly guessed consonant
CONSONANT_POINTS = 1

# cost of buying a vowel, does not depend on the number of occurrences
VOWEL_COST = 1

# points earned on each occurrence of hidden consonants at the time of
# solving the puzzle
CONSONANT_BONUS = 2

# players' names
PLAYER_ONE = 'Player One'
PLAYER_TWO = 'Player Two'

# menu options
CONSONANT = 'C'  # guess a consonant
VOWEL = 'V'      # buy a vowel
SOLVE = 'S'      # try to solve the puzzle
QUIT = 'Q'       # quit the game

# symbol used for hidden characters
HIDDEN = '^'

# Game types
HUMAN = 'P1'             # one player, human
HUMAN_HUMAN = 'PVP'      # two players, human+human (player vs player)
HUMAN_COMPUTER = 'PVE'   # two players, human+computer (player vs environment)

# computer difficulty levels
EASY = 'E'  # computer plays the "easy" strategy
HARD = 'H'  # computer plays the "hard" strategy

# all consonants and all vowels
ALL_CONSONANTS = 'bcdfghjklmnpqrstvwxyz'
ALL_VOWELS = 'aeiou'

# the order in which a computer player, hard difficulty level, will
# guess consonants
PRIORITY_CONSONANTS = 'tnrslhdcmpfygbwvkqxjz'


# We provide this function as an example.
# This function is already complete. You must not modify it.
def is_win(view: str, message: str) -> bool:
    """Return True if and only if message and view are a winning
    combination. That is, if and only if message and view are the same.

    >>> is_win('banana', 'banana')
    True
    >>> is_win('a^^le', 'apple')
    False
    >>> is_win('app', 'apple')
    False
    """

    return message == view


# We provide this function as an example of using a function as a helper.
# This function is already complete. You must not modify it.
def is_game_over(view: str, message: str, move: str) -> bool:
    """Return True if and only if message and view are a winning
    combination or move is QUIT.

    >>> is_game_over('a^^le', 'apple', VOWEL)
    False
    >>> is_game_over('a^^le', 'apple', 'Q')
    True
    >>> is_game_over('apple', 'apple', 'S')
    True
    """

    return move == QUIT or is_win(view, message)


# Helper function for computer_chooses_solve
# This function is already complete. You must not modify it.
def half_revealed(view: str) -> bool:
    """Return True if and only if at least half of the alphabetic
    characters in view are revealed.

    >>> half_revealed('')
    True
    >>> half_revealed('x')
    True
    >>> half_revealed('^')
    False
    >>> half_revealed('a^,^c!')
    True
    >>> half_revealed('a^b^^e ^c^d^^d')
    False
    """

    num_hidden = view.count(HIDDEN)
    num_alphabetic = 0
    for char in view:
        if char.isalpha():
            num_alphabetic = num_alphabetic + 1
    return num_alphabetic >= num_hidden


# Implement the required functions below.
#
# We have provided the complete docstring (but not the body!) for the first
# function you are to write.  Write a function body for the function
# is_human.
#
# The header and docstring of is_human is an example of where and how to use
# constants in the docstring. We use the default values of constants in
# the docstring examples, but must use the constants in the function body.

def is_human(current_player: str, game_type: str) -> bool:
    """Return True if and only if current_player represents a human in a
    game of type game_type.

    current_player is PLAYER_ONE or PLAYER_TWO.
    game_type is HUMAN, HUMAN_HUMAN, or HUMAN_COMPUTER.

    In a HUMAN game or a HUMAN_HUMAN game, a player is always
    human. In a HUMAN_COMPUTER game, PLAYER_ONE is human and
    PLAYER_TWO is computer.

    >>> is_human('Player One', 'P1')
    True
    >>> is_human('Player One', 'PVP')
    True
    >>> is_human('Player Two', 'PVP')
    True
    >>> is_human('Player One', 'PVE')
    True
    >>> is_human('Player Two', 'PVE')
    False
    """
    
    return game_type != HUMAN_COMPUTER or current_player == PLAYER_ONE

    # Complete the body of this function.


# Now define the other functions described in the handout.
# Follow the Function Design Recipe to produce complete functions for
# is_one_player_game, current_player_score, is_bonus_letter, 
# get_updated_char_view, calculate_score, next_player, is_fully_hidden,
# computer_chooses_solve, and remove_at_index.

def is_one_player_game(game_type: str) -> bool:
    """Return True if and only if game_type is a one-player game.

    >>> is_one_player_game(HUMAN)
    True
    >>> is_one_player_game(HUMAN_HUMAN)
    False
    >>> is_one_player_game(HUMAN_COMPUTER)
    False
    """

    return game_type == HUMAN


def current_player_score(p1_score: int, p2_score: int,
                         current_player: str) -> int:
    """Return the score for current_player.

    >>> current_player_score(0, 10, PLAYER_ONE)
    0
    >>> current_player_score(10, 0, PLAYER_TWO)
    0
    >>> current_player_score(10, 10, PLAYER_ONE)
    10
    >>> current_player_score(15, 2, PLAYER_TWO)
    2
    """
    if current_player == PLAYER_ONE:
        return p1_score
    return p2_score


def is_bonus_letter(current_view: str, letter: str, message: str) -> bool:
    """Return True if and only if letter is a hidden consonant in message.

    >>> is_bonus_letter('a^^le', 'p', 'apple')
    True
    >>> is_bonus_letter('c^r^^n^', 'c', 'current')
    False
    >>> is_bonus_letter('^un^^^^^', 'f', 'function')
    True
    >>> is_bonus_letter('b^na^^', 'a', 'banana')
    False
    """

    return (letter in ALL_CONSONANTS and letter in message
            and letter not in current_view)
    
    
def get_updated_char_view(view: str, message: str, char_index: int,
                          guess_char: str) -> str:
    """Return the updated view character at char_index.

    If guess_char matches the character in message at char_index, return that
    character. Otherwise, return the character from view at char_index.

    Precondition: 0 <= char_index < len(message)

    >>> get_updated_char_view('a^^le', 'apple', 2, 'p')
    'p'
    >>> get_updated_char_view('b^na^^', 'banana', 1, 'x')
    '^'
    >>> get_updated_char_view('t^^^', 'that', 3, 't')
    't'
    """

    if guess_char == message[char_index]:
        return message[char_index]
    return view[char_index]
    
    
def calculate_score(current_score: int, num_occurrences: int,
                    current_move: str) -> int:
    """Return the updated score after the current move.

    If current_move is CONSONANT, add CONSONANT_POINTS for each occurrence
    revealed. If current_move is VOWEL, subtract VOWEL_COST from the score.

    Precondition: current_move == CONSONANT or current_move == VOWEL

    >>> calculate_score(3, 4, CONSONANT)
    7
    >>> calculate_score(1, 3, VOWEL)
    0
    >>> calculate_score(0, 1, CONSONANT)
    1
    """

    if current_move == CONSONANT:
        return current_score + num_occurrences * CONSONANT_POINTS
    return current_score - VOWEL_COST
    
    
def next_player(current_player: str, num_occurrences_latest: int,
                game_type: str) -> str:
    """Return the player who should play the next turn.

    If this is a one_player game, return PLAYER_ONE. If this is a two_player
    game and num_occurrences_latest is greater than 0, return current_player
    because the player guessed correctly and plays again. Otherwise, return
    the other player.

    >>> next_player(PLAYER_ONE, 0, HUMAN)
    'Player One'
    >>> next_player(PLAYER_ONE, 1, HUMAN_HUMAN)
    'Player One'
    >>> next_player(PLAYER_ONE, 0, HUMAN_HUMAN)
    'Player Two'
    >>> next_player(PLAYER_TWO, 0, HUMAN_COMPUTER)
    'Player One'
    """

    if game_type == HUMAN or num_occurrences_latest > 0:
        return current_player
    if current_player == PLAYER_TWO:
        return PLAYER_ONE
    return PLAYER_TWO


def is_fully_hidden(current_view: str, index: int,
                    mystery_message: str) -> bool:
    """Return True if and only if the character in mystery_message at index is
    not revealed anywhere in current_view.

    Precondition: 0 <= index < len(mystery_message)

    >>> is_fully_hidden('a^^le', 1, 'apple')
    True
    >>> is_fully_hidden('m^^sage', 1, 'message')
    False
    >>> is_fully_hidden('b^na^^', 5, 'banana')
    False
    """

    if mystery_message[index] in current_view:
        return False
    return True


def computer_chooses_solve(current_view: str, difficulty: str,
                           consonant_left: str) -> bool:
    """Return True if and only if the computer should choose to solve.

    In HARD difficulty, the computer chooses to solve if at least half of the
    letters have been revealed or if there are no consonants left to guess.
    In EASY difficulty, the computer chooses to solve only if there are no
    consonants left to guess.

    >>> computer_chooses_solve('a^^^e', HARD, PRIORITY_CONSONANTS)
    False
    >>> computer_chooses_solve('m^^^^ge', EASY, PRIORITY_CONSONANTS)
    False
    >>> computer_chooses_solve('app^^', HARD, PRIORITY_CONSONANTS)
    True
    >>> computer_chooses_solve('message', EASY, '')
    True
    >>> computer_chooses_solve('apple', HARD, '')
    True
    """

    if consonant_left == '':
        return True
    elif half_revealed(current_view) and difficulty == HARD:
        return True
    else:
        return False

    
def remove_at_index(letters: str, potential_index: int) -> str:
    """Return letters with the character at poetntial_index removed.

    If potential_index is not a valid index in letters, return 
    letters unchanged.

    >>> remove_at_index('apple', 3)
    'appe'
    >>> remove_at_index('apple', 5)
    'apple'
    """

    if potential_index > len(letters) - 1:
        return letters
    return letters[:potential_index] + letters[potential_index + 1:]