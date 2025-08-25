import time
import random

# Practice sentences
sentences = [
    "Python is a powerful programming language.",
    "Hackathons are great for learning and networking.",
    "Practice makes perfect when typing fast.",
    "Code every day to improve your skills.",
    "Stay focused and keep challenging yourself."
]

def get_sentence():
    return random.choice(sentences)

def typing_test():
    print("Welcome to QuickType Typing Trainer!\n")
    sentence = get_sentence()
    print("Type this sentence as fast and accurately as you can:\n")
    print(f"-> {sentence}\n")

    input("Press Enter when you are ready...")
    start_time = time.time()
    typed = input("\nStart typing: ")
    end_time = time.time()

    time_taken = end_time - start_time
    words = len(sentence.split())
    wpm = words / (time_taken / 60)

    # Accuracy calculation
    correct_chars = sum(1 for a, b in zip(sentence, typed) if a == b)
    accuracy = (correct_chars / len(sentence)) * 100

    print("\n--- Results ---")
    print(f"Time taken: {time_taken:.2f} seconds")
    print(f"Words per minute (WPM): {wpm:.2f}")
    print(f"Accuracy: {accuracy:.2f}%")

if __name__ == "__main__":
    typing_test()
