import tkinter as tk
import random
from tkinter import messagebox

# List of country names for the game
countries = [
    'argentina', 'australia', 'brazil', 'canada', 'china', 'denmark', 
    'egypt', 'france', 'germany', 'greece', 'india', 'indonesia', 
    'italy', 'japan', 'kenya', 'mexico', 'nepal', 'nigeria', 
    'norway', 'pakistan', 'poland', 'portugal', 'russia', 'spain', 
    'sweden', 'switzerland', 'thailand', 'turkey', 'uganda', 'ukraine',
    'unitedstates', 'unitedkingdom', 'vietnam', 'zimbabwe'
]

# Function to shuffle the letters of a word (country name)
def scramble_word(word):
    scrambled = list(word)
    random.shuffle(scrambled)
    return ''.join(scrambled)

# Game class to handle the Tkinter interface and game logic
class WordScrambleGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Country Word Scramble Game")
        self.word = random.choice(countries)  # Randomly choose a country from the list
        self.scrambled_word = scramble_word(self.word)
        self.score = 0
        self.correct_streak = 0

        # Create GUI elements
        self.create_widgets()

    def create_widgets(self):
        # Label for scrambled word (country)
        self.word_label = tk.Label(self.root, text=self.scrambled_word, font=("Helvetica", 24))
        self.word_label.pack(pady=20)

        # Entry box for user input
        self.user_input = tk.Entry(self.root, font=("Helvetica", 18), bg='grey')
        self.user_input.pack(pady=10)

        # Submit button
        self.submit_button = tk.Button(self.root, text="Submit", font=("Helvetica", 16), command=self.check_word)
        self.submit_button.pack(pady=10)

        # Score label
        self.score_label = tk.Label(self.root, text=f"Score: {self.score}", font=("Helvetica", 18))
        self.score_label.pack(pady=10)

    def check_word(self):
        user_word = self.user_input.get().lower()
        if user_word == self.word:
            self.score += 1
            self.correct_streak += 1
            self.score_label.config(text=f"Score: {self.score}")

            if self.correct_streak == 5:
                messagebox.showinfo("Congratulations", "You won!")
                self.root.destroy()
                return

            messagebox.showinfo("Correct", "You guessed the country correctly!")
            self.reset_game()
        else:
            messagebox.showerror("Incorrect", "You lost, try again!")
            self.score = 0
            self.correct_streak = 0
            self.score_label.config(text=f"Score: {self.score}")
            self.reset_game()

    def reset_game(self):
        # Pick a new country name and scramble it
        self.word = random.choice(countries)
        self.scrambled_word = scramble_word(self.word)
        self.word_label.config(text=self.scrambled_word)
        self.user_input.delete(0, tk.END)

if __name__ == "__main__":
    root = tk.Tk()
    game = WordScrambleGame(root)
    root.mainloop()
