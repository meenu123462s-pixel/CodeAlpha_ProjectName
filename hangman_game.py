import random

def hangman():
    words = ["python", "coding", "laptop", "program", "developer"]
    word = random.choice(words)
    guessed = []
    attempts = 6
    
    print("🎮 Welcome to Hangman Game!")
    print("-" * 40)
    
    while attempts > 0:
        # Display word progress
        display = ""
        for letter in word:
            if letter in guessed:
                display += letter + " "
            else:
                display += "_ "
        
        print(f"\nWord: {display}")
        print(f"Attempts left: {attempts} ❤️")
        print(f"Guessed letters: {', '.join(guessed) if guessed else 'None'}")
        
        # Check if won
        if "_" not in display:
            print("🎉 Congratulations! You guessed the word:", word)
            break
            
        # Get guess
        guess = input("\nEnter a letter: ").lower().strip()
        
        if len(guess) != 1:
            print("❌ Enter only one letter!")
            continue
        elif guess in guessed:
            print("⚠️ Already guessed this letter!")
            continue
        
        guessed.append(guess)
        
        if guess in word:
            print("✅ Correct!")
        else:
            attempts -= 1
            print(f"❌ Wrong! {attempts} attempts remaining!")
    
    if attempts == 0:
        print(f"\n💀 Game Over! The word was: {word}")

hangman()