import tkinter as tk
from tkinter import simpledialog 
import time
import random
import json
import os
import sys

# --- Game Configuration ---
# NOTE: Rooms are now grouped into tiers for Progressive Difficulty (Total 60 Rooms)
ALL_ROOMS = {
    # --- Existing Rooms (Tier: Mixed) ---
    1: {
        "title": "Chamber 1: The Cryptic Library",
        "clue": "Puzzle: What has an eye but cannot see? (Enter the answer)",
        "hint": "Think about items used for sewing or fabric repair.",
        "solution": "needle",
    },
    2: {
        "title": "Chamber 2: The Alchemist's Lab",
        "clue": "Puzzle: The combination is the number of sides on a triangle, multiplied by the number of letters in 'EXIT'. (Enter the answer)",
        "hint": "The first number is the smallest polygon. The second is four.",
        "solution": "12",  # 3 sides * 4 letters = 12
    },
    3: {
        "title": "Chamber 3: The Final Vault Ante-Chamber",
        "clue": "Riddle: I speak without a mouth and hear without ears. I have no body, but I come alive with wind. What am I? (Enter the answer)",
        "hint": "You hear me when sound bounces off a surface.",
        "solution": "echo",
    },
    4: {
        "title": "Chamber 4: The Time Chamber",
        "clue": "Riddle: What always runs but never walks, often murmurs, never talks, has a bed but never sleeps, and has a mouth but never eats? (Enter the answer)",
        "hint": "This is a geological feature often found in nature.",
        "solution": "river",
    },
    5: {
        "title": "Chamber 5: The Master Key",
        "clue": "Riddle: To unlock the final door, you must spell out the word 'FREEDOM' backwards. (Enter the answer)",
        "hint": "The word starts with M and ends with F.",
        "solution": "modeerf",
    },
    6: {
        "title": "Chamber 6: The Pit of Sacrifice",
        "clue": "Riddle: I am always hungry, I must always be fed, the finger I lick will soon turn red. What am I? (Enter the answer)",
        "hint": "This thing is often kept under control, but can grow rapidly.",
        "solution": "fire",
    },
    7: {
        "title": "Chamber 7: The Labyrinth of Letters",
        "clue": "Riddle: I have cities, but no houses; forests, but no trees; and water, but no fish. What am I? (Enter the answer)",
        "hint": "It helps you navigate the world.",
        "solution": "map",
    },
    8: {
        "title": "Chamber 8: The Shadow Gate",
        "clue": "Riddle: What is full of holes but still holds water? (Enter the answer)",
        "hint": "This item is used for washing.",
        "solution": "sponge",
    },
    9: {
        "title": "Chamber 9: The Mirror Room",
        "clue": "Riddle: What question can you never answer yes to? (Enter the answer)",
        "hint": "You must be awake to do this.",
        "solution": "are you asleep yet",
    },
    10: {
        "title": "Chamber 10: The Whispering Clock",
        "clue": "Riddle: What can be broken, but is never held? (Enter the answer)",
        "hint": "A promise is the easiest thing to break.",
        "solution": "promise",
    },
    # --- New Rooms (Starting ID 11) ---
    11: {
        "title": "Chamber 11: The Floating Bridge",
        "clue": "Riddle: What is always coming, but never arrives? (Enter the answer)",
        "hint": "It's a concept related to clocks and calendars.",
        "solution": "tomorrow",
    },
    12: {
        "title": "Chamber 12: The Frozen Lock",
        "clue": "Riddle: What belongs to you, but other people use it more than you do? (Enter the answer)",
        "hint": "It's what people call you.",
        "solution": "name",
    },
    13: {
        "title": "Chamber 13: The Silent Bell",
        "clue": "Riddle: What is light as a feather, but even the strongest person can't hold it for long? (Enter the answer)",
        "hint": "You expel it from your body.",
        "solution": "breath",
    },
    14: {
        "title": "Chamber 14: The Invisible Wall",
        "clue": "Riddle: I have many keys but can't open a single door. What am I? (Enter the answer)",
        "hint": "Think about musical instruments.",
        "solution": "piano",
    },
    15: {
        "title": "Chamber 15: The Endless Hallway",
        "clue": "Riddle: I have cities, but no houses; forests, but no trees; and water, but no fish. What am I? (Enter the answer)",
        "hint": "You use it to navigate.",
        "solution": "map",
    },
    16: {
        "title": "Chamber 16: The Paper Cage",
        "clue": "Riddle: What question can you never answer yes to? (Enter the answer)",
        "hint": "You must be awake to do this.",
        "solution": "are you asleep yet",
    },
    17: {
        "title": "Chamber 17: The Glass Maze",
        "clue": "Riddle: What is full of holes but still holds water? (Enter the answer)",
        "hint": "An item used for cleaning.",
        "solution": "sponge",
    },
    18: {
        "title": "Chamber 18: The Dark Passage",
        "clue": "Riddle: What can be broken, but is never held? (Enter the answer)",
        "hint": "A type of social agreement.",
        "solution": "promise",
    },
    19: {
        "title": "Chamber 19: The Hungry Fireplace",
        "clue": "Riddle: I am always hungry, I must always be fed, the finger I lick will soon turn red. What am I? (Enter the answer)",
        "hint": "Used for cooking and heat.",
        "solution": "fire",
    },
    20: {
        "title": "Chamber 20: The Clockwork Spider",
        "clue": "Riddle: I have an eye but cannot see. What am I? (Enter the answer)",
        "hint": "Used for sewing.",
        "solution": "needle",
    },
    21: {
        "title": "Chamber 21: The Echoing Chamber",
        "clue": "Riddle: I speak without a mouth and hear without ears. What am I? (Enter the answer)",
        "hint": "You hear me when sound bounces.",
        "solution": "echo",
    },
    22: {
        "title": "Chamber 22: The Empty Well",
        "clue": "Riddle: What is the end of everything? (Enter the answer)",
        "hint": "The last letter of a long word.",
        "solution": "g",
    },
    23: {
        "title": "Chamber 23: The Shifting Sand",
        "clue": "Riddle: What has one head, one foot, and four legs? (Enter the answer)",
        "hint": "An item you sit on.",
        "solution": "bed",
    },
    24: {
        "title": "Chamber 24: The Lost Garden",
        "clue": "Riddle: I have roots as nobody sees, I am taller than trees, Up, up I go, and yet I never grow. What am I? (Enter the answer)",
        "hint": "A massive land feature.",
        "solution": "mountain",
    },
    25: {
        "title": "Chamber 25: The Golden Compass",
        "clue": "Riddle: What is always in front of you but can’t be seen? (Enter the answer)",
        "hint": "It dictates what happens next.",
        "solution": "future",
    },
    26: {
        "title": "Chamber 26: The Emerald Serpent",
        "clue": "Riddle: What has a neck but no head, and a body but no legs? (Enter the answer)",
        "hint": "You drink from it.",
        "solution": "bottle",
    },
    27: {
        "title": "Chamber 27: The Iron Maiden",
        "clue": "Riddle: What has no voice, but speaks volumes? (Enter the answer)",
        "hint": "Something you hold in your hands and read.",
        "solution": "book",
    },
    28: {
        "title": "Chamber 28: The Sunken Ship",
        "clue": "Riddle: What goes up but never comes down? (Enter the answer)",
        "hint": "This increases with every passing moment.",
        "solution": "age",
    },
    29: {
        "title": "Chamber 29: The Grimoire's Seal",
        "clue": "Riddle: What has to be broken before you can use it? (Enter the answer)",
        "hint": "It protects a fragile food item.",
        "solution": "egg",
    },
    30: {
        "title": "Chamber 30: The Jester's Hat",
        "clue": "Riddle: I am tall when I am young, and I am short when I am old. What am I? (Enter the answer)",
        "hint": "Used for illumination.",
        "solution": "candle",
    },
    31: {
        "title": "Chamber 31: The Philosopher's Stone",
        "clue": "Puzzle: What is next in the sequence: O, T, T, F, F, S, S, E, N, __? (Enter the answer)",
        "hint": "The sequence is the first letter of numbers (One, Two, Three...).",
        "solution": "T", # Ten
    },
    32: {
        "title": "Chamber 32: The Dragon's Tooth",
        "clue": "Riddle: What is cut on a table, but never eaten? (Enter the answer)",
        "hint": "Used for playing games.",
        "solution": "deck of cards",
    },
    33: {
        "title": "Chamber 33: The Time Keeper",
        "clue": "Riddle: What is always wet? (Enter the answer)",
        "hint": "Found in the ocean.",
        "solution": "tongue",
    },
    34: {
        "title": "Chamber 34: The Shadow Weaver",
        "clue": "Riddle: What has four fingers and a thumb, but is not alive? (Enter the answer)",
        "hint": "Worn on hands.",
        "solution": "glove",
    },
    35: {
        "title": "Chamber 35: The Endless Library",
        "clue": "Riddle: What is the longest word in the English language? (Enter the answer)",
        "hint": "It has a high count of letters and is related to a feeling.",
        "solution": "smiles",
    },
    36: {
        "title": "Chamber 36: The Wizard's Wardrobe",
        "clue": "Riddle: Where can you find cities, towns, shops, and streets but no people? (Enter the answer)",
        "hint": "It helps you navigate the world.",
        "solution": "map",
    },
    37: {
        "title": "Chamber 37: The Crystal Ball",
        "clue": "Riddle: What is put on a table and cut, but never eaten? (Enter the answer)",
        "hint": "Used for playing games.",
        "solution": "deck of cards",
    },
    38: {
        "title": "Chamber 38: The Moon Gate",
        "clue": "Riddle: What has a neck but no head? (Enter the answer)",
        "hint": "You wear it for warmth.",
        "solution": "shirt",
    },
    39: {
        "title": "Chamber 39: The Mirror of Fate",
        "clue": "Riddle: What do you fill with empty bottles? (Enter the answer)",
        "hint": "Something that holds things.",
        "solution": "refrigerator",
    },
    40: {
        "title": "Chamber 40: The Golem's Heart",
        "clue": "Riddle: What can travel all around the world while staying in a corner? (Enter the answer)",
        "hint": "Used for sending messages.",
        "solution": "stamp",
    },
    41: {
        "title": "Chamber 41: The Abyss Door",
        "clue": "Riddle: What has one mouth but no body, and one head but no hair? (Enter the answer)",
        "hint": "Found in nature, often at the base of mountains.",
        "solution": "river",
    },
    42: {
        "title": "Chamber 42: The Cosmic Key",
        "clue": "Riddle: What occurs once in every minute, twice in every moment, but never in a thousand years? (Enter the answer)",
        "hint": "A letter that is found often.",
        "solution": "m",
    },
    43: {
        "title": "Chamber 43: The Serpent’s Tongue",
        "clue": "Riddle: What is the only thing that you can break when you say it? (Enter the answer)",
        "hint": "It is an agreement.",
        "solution": "silence",
    },
    44: {
        "title": "Chamber 44: The Final Rune",
        "clue": "Riddle: What has 13 hearts, but no other organs? (Enter the answer)",
        "hint": "Used for playing games.",
        "solution": "deck of cards",
    },
    45: {
        "title": "Chamber 45: The Chronos Chamber",
        "clue": "Riddle: What is always coming, but never arrives? (Enter the answer)",
        "hint": "It's a concept related to clocks and calendars.",
        "solution": "tomorrow",
    },
    46: {
        "title": "Chamber 46: The Mind Thief",
        "clue": "Riddle: What has a mouth but never speaks, and a bed but never sleeps? (Enter the answer)",
        "hint": "Found in nature.",
        "solution": "river",
    },
    47: {
        "title": "Chamber 47: The Memory Labyrinth",
        "clue": "Riddle: What has no life, but can die? (Enter the answer)",
        "hint": "Found in the ocean.",
        "solution": "battery",
    },
    48: {
        "title": "Chamber 48: The Soul Cage",
        "clue": "Riddle: What is put on a table and cut, but never eaten? (Enter the answer)",
        "hint": "Used for playing games.",
        "solution": "deck of cards",
    },
    49: {
        "title": "Chamber 49: The Void Gate",
        "clue": "Riddle: What is the longest word in the English language? (Enter the answer)",
        "hint": "It has a high count of letters.",
        "solution": "smiles",
    },
    50: {
        "title": "Chamber 50: The Immortal Vault",
        "clue": "Riddle: What can travel all around the world while staying in a corner? (Enter the answer)",
        "hint": "Used for sending messages.",
        "solution": "stamp",
    },
    51: {
        "title": "Chamber 51: The Gravity Well",
        "clue": "Riddle: What has cities, but no houses; forests, but no trees; and water, but no fish? (Enter the answer)",
        "hint": "You use it to navigate.",
        "solution": "map",
    },
    52: {
        "title": "Chamber 52: The Obsidian Lock",
        "clue": "Riddle: What is always in front of you but can’t be seen? (Enter the answer)",
        "hint": "It dictates what happens next.",
        "solution": "future",
    },
    53: {
        "title": "Chamber 53: The Time Anchor",
        "clue": "Riddle: I am always hungry, I must always be fed, the finger I lick will soon turn red. What am I? (Enter the answer)",
        "hint": "Used for cooking and heat.",
        "solution": "fire",
    },
    54: {
        "title": "Chamber 54: The Zero Point",
        "clue": "Riddle: I have an eye but cannot see. What am I? (Enter the answer)",
        "hint": "Used for sewing.",
        "solution": "needle",
    },
    55: {
        "title": "Chamber 55: The Nexus Chamber",
        "clue": "Riddle: I speak without a mouth and hear without ears. What am I? (Enter the answer)",
        "hint": "You hear me when sound bounces.",
        "solution": "echo",
    },
    56: {
        "title": "Chamber 56: The Entropy Maze",
        "clue": "Riddle: What is the end of everything? (Enter the answer)",
        "hint": "The last letter of a long word.",
        "solution": "g",
    },
    57: {
        "title": "Chamber 57: The Quantum Key",
        "clue": "Riddle: What has one head, one foot, and four legs? (Enter the answer)",
        "hint": "An item you sit on.",
        "solution": "bed",
    },
    58: {
        "title": "Chamber 58: The Infinite Loop",
        "clue": "Riddle: I have roots as nobody sees, I am taller than trees, Up, up I go, and yet I never grow. What am I? (Enter the answer)",
        "hint": "A massive land feature.",
        "solution": "mountain",
    },
    59: {
        "title": "Chamber 59: The Dark Matter",
        "clue": "Riddle: What is the shortest month? (Enter the answer)",
        "hint": "It is related to the number of letters in its name.",
        "solution": "may",
    },
    60: {
        "title": "Chamber 60: The Final Chamber",
        "clue": "Riddle: What runs around the whole yard without moving? (Enter the answer)",
        "hint": "Used for enclosure.",
        "solution": "fence",
    },
}

TOTAL_ATTEMPTS = 5
MAX_HINTS = 3 
GAME_DURATION_SECONDS = 300 # 5 minutes (300 seconds)
ROOMS_TO_SOLVE = 7 # Game length is 7 rooms

# Progressive Difficulty Tiers 
DIFFICULTY_TIERS = {
    # 19 easy rooms
    'easy': [1, 2, 3, 4, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25],
    # 18 medium rooms
    'medium': [5, 6, 7, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40],
    # 23 hard rooms
    'hard': [8, 9, 10, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60]
}
# The sequence of tiers for the 7 rooms: Easy -> Easy -> Medium -> Medium -> Hard -> Hard -> Hard
ROOM_TIER_SEQUENCE = ['easy', 'easy', 'medium', 'medium', 'hard', 'hard', 'hard'] 


class EscapeGame(tk.Tk):
    """
    Text-based Escape Room game, managing GUI and core game logic.
    """
    def __init__(self):
        super().__init__()
        self.title("The Digital Escape Room")
        self.attributes('-fullscreen', True) 

        # Game State
        self.total_attempts_left = TOTAL_ATTEMPTS
        self.current_room_index = 0  
        self.active_room_keys = []   
        self.running = False 
        self.clue_typing_id = None 
        self.timer_id = None 
        self.is_paused = False 
        self.pause_start_time = 0.0 
        self.time_spent_paused = 0.0 
        self.hints_used = 0 
        
        # Leaderboard setup
        self.leaderboard_file = "leaderboard.json"
        self.leaderboard = self.load_leaderboard()
        
        # Configure styles
        self.configure(bg="#2c3e50")
        self.option_add('*Font', 'Inter 14') 
        
        # Create all game widgets
        self.create_game_ui()
        
        # Start with the welcome screen
        self.create_start_screen()

    # --- Leaderboard Methods ---
    def load_leaderboard(self):
        """Loads leaderboard from JSON file."""
        if os.path.exists(self.leaderboard_file):
            with open(self.leaderboard_file, 'r') as f:
                try:
                    return json.load(f)
                except json.JSONDecodeError:
                    return []
        return []

    def save_leaderboard(self, player_name, time_taken):
        """Saves score to leaderboard file and updates internal list."""
        self.leaderboard.append({"name": player_name, "time": round(time_taken, 2)})
        # Sort by time ascending
        self.leaderboard.sort(key=lambda x: x['time'])
        # Keep only top 5 scores
        self.leaderboard = self.leaderboard[:5] 
        try:
            with open(self.leaderboard_file, 'w') as f:
                json.dump(self.leaderboard, f, indent=4)
        except Exception as e:
            # Fallback for environments where file writing is restricted
            print(f"Could not save leaderboard: {e}")

    # --- Game Setup Methods ---
    def select_random_rooms(self):
        """Selects rooms based on progressive difficulty tiers."""
        self.active_room_keys = []
        
        for tier_key in ROOM_TIER_SEQUENCE:
            tier_pool = DIFFICULTY_TIERS[tier_key]
            
            # Filter out keys already selected to ensure uniqueness across the 7 rooms
            available_pool = [key for key in tier_pool if key not in self.active_room_keys]
            
            if not available_pool:
                # Fallback: if a tier is unexpectedly empty, grab a random key from the main pool
                all_keys = list(ALL_ROOMS.keys())
                random_key = random.choice([k for k in all_keys if k not in self.active_room_keys])
                self.active_room_keys.append(random_key)
            else:
                # Select one random room from the available tier pool
                selected_key = random.choice(available_pool)
                self.active_room_keys.append(selected_key)
                
        self.current_room_index = 0
        

    def create_game_ui(self):
        """Creates all persistent UI elements (Top, Main, Bottom frames)."""
        
        # Top Frame (Title, Timer, Progress Bar)
        self.top_frame = tk.Frame(self, bg="#34495e", padx=40, pady=15) 
        self.top_frame.columnconfigure(0, weight=1) 
        self.top_frame.columnconfigure(1, weight=1) 
        self.top_frame.columnconfigure(2, weight=1) 

        self.room_label = tk.Label(self.top_frame, text="", font=("Inter", 18, "bold"), bg="#34495e", fg="white") 
        self.room_label.grid(row=0, column=0, sticky='w')

        self.timer_label = tk.Label(self.top_frame, text="Time: 05:00", font=("Inter", 16, "bold"), bg="#34495e", fg="#f1c40f")
        self.timer_label.grid(row=0, column=1, sticky='n') 

        # Progress Bar Canvas
        self.progress_canvas = tk.Canvas(self.top_frame, width=300, height=20, bg="#2c3e50", highlightthickness=0)
        self.progress_canvas.grid(row=0, column=2, sticky='e')

        # Main Content Frame (Clue and Input)
        self.main_frame = tk.Frame(self, bg="#ecf0f1", padx=50, pady=40)
        self.main_frame.grid_columnconfigure(0, weight=1)

        # Clue display with typing effect
        self.clue_display = tk.Label(self.main_frame, text="", wraplength=700, justify=tk.CENTER,
                                      font=("Courier", 16), bg="#ecf0f1", fg="#2c3e50", height=5)
        self.clue_display.grid(row=0, column=0, pady=(10, 30), sticky="ew")

        # Hint Label
        self.hint_label = tk.Label(self.main_frame, text="", wraplength=700, justify=tk.CENTER,
                                      font=("Inter", 14, "italic"), bg="#ecf0f1", fg="#f39c12")
        self.hint_label.grid(row=1, column=0, pady=(0, 20), sticky="ew")

        # Input and Button Frame
        input_frame = tk.Frame(self.main_frame, bg="#ecf0f1")
        input_frame.grid(row=2, column=0, pady=10, sticky="ew")
        input_frame.grid_columnconfigure(0, weight=1)
        input_frame.grid_columnconfigure(1, weight=1)
        
        tk.Label(input_frame, text="Your Guess:", font=("Inter", 14), bg="#ecf0f1", fg="#7f8c8d").grid(row=0, column=0, columnspan=2, sticky="w", pady=(5, 0))

        self.input_entry = tk.Entry(input_frame, width=50, font=("Inter", 18), bd=2, relief=tk.FLAT)
        self.input_entry.grid(row=1, column=0, columnspan=2, pady=(0, 15), ipady=10, sticky="ew")
        self.input_entry.bind('<Return>', lambda event=None: self.check_solution())

        self.submit_button = tk.Button(input_frame, text="Unlock Door", command=self.check_solution,
                                       bg="#3498db", fg="white", activebackground="#2980b9",
                                       relief=tk.FLAT, bd=0, padx=20, pady=10)
        self.submit_button.grid(row=2, column=0, padx=5, sticky="ew")

        self.hint_button = tk.Button(input_frame, text="Get Hint (3 Left)", command=self.show_hint,
                                     bg="#f39c12", fg="white", activebackground="#e67e22",
                                     relief=tk.FLAT, bd=0, padx=20, pady=10)
        self.hint_button.grid(row=2, column=1, padx=5, sticky="ew")

        # Bottom Frame (Attempts Bar and Pause Button)
        self.bottom_frame = tk.Frame(self, bg="#34495e", padx=40, pady=15)
        self.bottom_frame.grid_columnconfigure(0, weight=1)
        self.bottom_frame.grid_columnconfigure(1, weight=1)
        
        self.attempts_display = tk.Label(self.bottom_frame, text="", bg="#34495e", fg="#e74c3c", font=("Inter", 18, "bold"))
        self.attempts_display.grid(row=0, column=0, sticky='w')
        
        # Pause Button
        self.pause_button = tk.Button(self.bottom_frame, text="Pause Game", command=self.toggle_pause,
                                      bg="#f1c40f", fg="#2c3e50", activebackground="#e67e22",
                                      relief=tk.FLAT, bd=0, padx=20, pady=5, font=("Inter", 16, "bold"))
        self.pause_button.grid(row=0, column=1, sticky='e')


    def create_start_screen(self):
        """Displays the initial welcome screen and leaderboard."""
        self.start_frame = tk.Frame(self, bg="#2c3e50", padx=50, pady=50)
        self.start_frame.pack(expand=True, fill='both')

        tk.Label(self.start_frame, text="The Digital Escape Room", font=("Inter", 30, "bold"), 
                 bg="#2c3e50", fg="#f1c40f", pady=20).pack()

        # Text reflects the 7 puzzles
        tk.Label(self.start_frame, text=f"Solve {ROOMS_TO_SOLVE} puzzles in a progressively difficult order.", 
                 font=("Inter", 16), bg="#2c3e50", fg="white", pady=10).pack()
        
        tk.Label(self.start_frame, text=f"Constraints: {TOTAL_ATTEMPTS} attempts total and {MAX_HINTS} global hints.", 
                 font=("Inter", 16, "italic"), bg="#2c3e50", fg="#e74c3c", pady=10).pack()
        
        start_button = tk.Button(self.start_frame, text="Start Escape (New Game)", command=self.start_game,
                                 bg="#2ecc71", fg="white", activebackground="#27ae60",
                                 relief=tk.FLAT, bd=0, padx=30, pady=15, font=("Inter", 18, "bold"))
        start_button.pack(pady=20)
        
        # Leaderboard Display
        lb_frame = tk.Frame(self.start_frame, bg="#34495e", padx=20, pady=10)
        lb_frame.pack(pady=20)
        tk.Label(lb_frame, text="--- High Scores ---", font=("Inter", 16, "bold"), 
                 bg="#34495e", fg="#f1c40f").pack()
        
        if self.leaderboard:
            for i, score in enumerate(self.leaderboard):
                time_str = time.strftime('%M:%S', time.gmtime(score['time']))
                tk.Label(lb_frame, text=f"#{i+1}: {score['name']} - {time_str}", 
                         bg="#34495e", fg="white").pack(anchor='w', padx=10)
        else:
            tk.Label(lb_frame, text="No scores yet. Be the first!", 
                     bg="#34495e", fg="gray").pack()

    def start_game(self):
        """Initializes game state and switches to the main game UI."""
        self.start_frame.pack_forget()
        
        self.top_frame.pack(fill='x')
        self.main_frame.pack(expand=True, fill='both')
        self.bottom_frame.pack(fill='x')
        
        self.select_random_rooms()
        self.total_attempts_left = TOTAL_ATTEMPTS
        self.hints_used = 0 
        self.is_paused = False
        self.time_spent_paused = 0.0
        self.pause_button.config(text="Pause Game", bg="#f1c40f", state=tk.NORMAL)
        
        self.start_time = time.time()
        self.running = True
        
        self.update_room()
        self.update_timer()
        
    # --- Gameplay Logic ---

    def toggle_pause(self):
        """Toggles the game's running/paused state."""
        if not self.running and not self.is_paused: return 

        if self.is_paused:
            # RESUME
            self.is_paused = False
            self.time_spent_paused += (time.time() - self.pause_start_time)
            self.update_timer() 
            self.pause_button.config(text="Pause Game", bg="#f1c40f")
            self.input_entry.config(state=tk.NORMAL)
            self.submit_button.config(state=tk.NORMAL)
            self.hint_button.config(state=tk.NORMAL if self.hints_used < MAX_HINTS else tk.DISABLED)
            current_data = ALL_ROOMS[self.active_room_keys[self.current_room_index]]
            self.clue_display.config(text=current_data['clue'])
        else:
            # PAUSE
            self.is_paused = True
            self.pause_start_time = time.time() 
            if self.timer_id: self.after_cancel(self.timer_id) 
            self.pause_button.config(text="RESUMED", bg="#e74c3c")
            self.clue_display.config(text="Game Paused. Click RESUMED to continue.")
            self.input_entry.config(state=tk.DISABLED)
            self.submit_button.config(state=tk.DISABLED)
            self.hint_button.config(state=tk.DISABLED)

    def show_hint(self):
        """Displays the hint for the current room and tracks global hint usage."""
        if not self.running or self.is_paused: return
        
        if self.hints_used < MAX_HINTS:
            self.hints_used += 1
            current_data = ALL_ROOMS[self.active_room_keys[self.current_room_index]]
            self.hint_label.config(text=f"Hint: {current_data['hint']}")
        
        # Disable if max hints reached, or if used for this room
        if self.hints_used >= MAX_HINTS:
            self.hint_button.config(state=tk.DISABLED, text="Max Hints Used")
        else:
            self.hint_button.config(state=tk.DISABLED, text=f"Hint Used ({MAX_HINTS - self.hints_used} Left)")

    def check_solution(self):
        """Validates the user's input against the room's solution."""
        if not self.running or self.is_paused: return

        # IMPORTANT: Input is converted to lowercase internally for robust checking
        user_input = self.input_entry.get().strip().lower()
        self.input_entry.delete(0, tk.END)
        current_key = self.active_room_keys[self.current_room_index]
        current_data = ALL_ROOMS[current_key]

        # Ensure typing animation is finished before checking
        if self.clue_typing_id:
            self.after_cancel(self.clue_typing_id)
            self.clue_display.config(text=current_data['clue'])
            self.clue_typing_id = None
            
        if user_input == current_data['solution']:
            self.current_room_index += 1
            
            if self.current_room_index < ROOMS_TO_SOLVE:
                self.hint_label.config(text="Success! Door unlocked. Prepare for the next challenge.", fg="#2ecc71")
                self.after(1000, self.update_room)
            else:
                self.end_game(True)
        else:
            self.total_attempts_left -= 1
            
            if self.total_attempts_left <= 0:
                self.end_game(False)
            else:
                self.hint_label.config(text=f"Incorrect! Total attempts remaining: {self.total_attempts_left}", fg="#e74c3c")
            
            self._update_attempts_display()

    def update_room(self):
        """Loads the next puzzle and starts the typing animation."""
        
        if self.clue_typing_id:
             self.after_cancel(self.clue_typing_id)
        
        current_key = self.active_room_keys[self.current_room_index]
        current_data = ALL_ROOMS[current_key]
        
        # Room count reflects new ROOMS_TO_SOLVE (7)
        self.room_label.config(text=f"ROOM {self.current_room_index + 1} / {ROOMS_TO_SOLVE}: {current_data['title']}")
        self.hint_label.config(text="") 
        
        # Update hint button state based on global hint count
        if self.hints_used < MAX_HINTS:
            self.hint_button.config(state=tk.NORMAL, text=f"Get Hint ({MAX_HINTS - self.hints_used} Left)")
        else:
            self.hint_button.config(state=tk.DISABLED, text="Max Hints Used")
        
        # Start typing animation
        self.clue_display.config(text="") 
        self.start_typing_animation(current_data['clue'])
        
        self._update_attempts_display()
        self._update_progress_bar() 

    def start_typing_animation(self, full_text, index=0):
        """Simulates text being typed out character by character."""
        if index < len(full_text):
            current_text = self.clue_display.cget("text")
            # Append next character and add a temporary cursor for effect
            new_text = full_text[:index+1] + "|"
            self.clue_display.config(text=new_text)
            self.clue_typing_id = self.after(50, lambda: self.start_typing_animation(full_text, index + 1))
        else:
            # Remove cursor once typing is done
            self.clue_display.config(text=full_text)
            self.clue_typing_id = None
        
    # --- UI Helper Methods ---
    def _update_attempts_display(self):
        """Updates the visual heart display for total attempts remaining."""
        hearts = " ♥" * self.total_attempts_left + " ♡" * (TOTAL_ATTEMPTS - self.total_attempts_left)
        self.attempts_display.config(text=f"Attempts: {hearts}")

    def _update_progress_bar(self):
        """Updates the visual progress bar based on rooms solved."""
        width = 300
        height = 20
        solved_count = self.current_room_index
        total_count = ROOMS_TO_SOLVE
        fill_width = (solved_count / total_count) * width
        
        self.progress_canvas.delete("all")
        
        # Draw background track
        self.progress_canvas.create_rectangle(0, 0, width, height, fill="#34495e", outline="#34495e")
        
        # Draw fill bar
        self.progress_canvas.create_rectangle(0, 0, fill_width, height, fill="#2ecc71", outline="#2ecc71")
        
        # Draw text overlay
        self.progress_canvas.create_text(width / 2, height / 2, 
                                         text=f"Rooms Solved: {solved_count}/{total_count}", 
                                         fill="white", font=("Inter", 10, "bold"))

    def update_timer(self):
        """Updates the timer every second and checks for timeout."""
        if not self.running or self.is_paused:
            return

        elapsed_time = time.time() - self.start_time - self.time_spent_paused
        remaining_time = max(0, GAME_DURATION_SECONDS - elapsed_time)
        
        minutes = int(remaining_time // 60)
        seconds = int(remaining_time % 60)
        
        self.timer_label.config(text=f"Time: {minutes:02d}:{seconds:02d}")

        if remaining_time <= 0:
            self.end_game(False)
        else:
            self.timer_id = self.after(1000, self.update_timer)

    # --- Game End and Restart ---

    def end_game(self, win):
        """Ends the game and displays the appropriate win/loss screen."""
        self.running = False
        
        # Explicitly cancel pending after calls to prevent errors on cleanup
        if self.clue_typing_id: self.after_cancel(self.clue_typing_id)
        if self.timer_id: self.after_cancel(self.timer_id)
            
        self.top_frame.pack_forget()
        self.main_frame.pack_forget()
        if hasattr(self, 'bottom_frame'): 
            self.bottom_frame.pack_forget()
        
        final_time = 0
        if win:
            final_time = time.time() - self.start_time - self.time_spent_paused
            result_text = f"VICTORY! All Doors Unlocked!"
            # Detail text reflects the 7 puzzles
            detail_text = f"You solved all {ROOMS_TO_SOLVE} puzzles in {time.strftime('%M:%S', time.gmtime(final_time))}!"
            color = "#2ecc71"
            
            # Leaderboard Submission (Only on Win)
            self.after(100, lambda: self.prompt_for_score(final_time))
            
        else:
            result_text = "GAME OVER: The Vault Remains Sealed"
            if self.total_attempts_left <= 0:
                detail_text = f"You ran out of attempts (Total: {TOTAL_ATTEMPTS}). The system locked the final vault."
            else:
                detail_text = f"Time ran out ({GAME_DURATION_SECONDS//60} minutes). The system sealed the vault."
            color = "#e74c3c"

        # Create end game frame
        end_frame = tk.Frame(self, bg="#2c3e50")
        end_frame.pack(expand=True, fill='both')

        tk.Label(end_frame, text=result_text, font=("Inter", 36, "bold"), bg="#2c3e50", fg=color, pady=40).pack()
        tk.Label(end_frame, text=detail_text, font=("Inter", 16), wraplength=500, bg="#2c3e50", fg="white", pady=10).pack()
        
        # Restart button
        tk.Button(end_frame, text="Play Again", command=lambda: self._restart_game(end_frame),
                  bg="#3498db", fg="white", activebackground="#2980b9",
                  relief=tk.FLAT, bd=0, padx=20, pady=10, font=("Inter", 18, "bold")).pack(pady=50)

    def prompt_for_score(self, final_time):
        """Prompts user for name after a win and saves score."""
        name = simpledialog.askstring("High Score", "Congratulations! Enter your name for the leaderboard:", parent=self)
        if name and name.strip():
            self.save_leaderboard(name.strip(), final_time)
            # Reload the start screen to show the new score
            self._restart_game(None) 
            
    def _restart_game(self, old_frame):
        """Resets the game state and starts a new session."""
        if old_frame:
            old_frame.destroy()
        
        # Ensure latest leaderboard is loaded before showing start screen
        self.leaderboard = self.load_leaderboard() 
        self.create_start_screen()

if __name__ == "__main__":
    try:
        app = EscapeGame()
        app.mainloop()
    except Exception as e:
        print(f"An error occurred during game execution: {e}")