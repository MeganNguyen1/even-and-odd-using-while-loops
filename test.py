import time
# Helper function to print text slowly for a fun effect
def cool_print(text, delay=0.03):
    """Prints text slowly, one character at a time."""
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print() # Move to the next line
def print_header(title):
    """Prints a fun, formatted header."""
    cool_print("\n" + "=" * 40)
    cool_print(f"🚀 {title} 🚀")
    cool_print("=" * 40)
def run_quiz():
    """Runs the multiple-choice quiz part."""
    print_header("Part 1: The Quiz Mission")
    cool_print("Answer with 'a', 'b', or 'c' for each question.")
    time.sleep(1)
    questions = [
        {
            "prompt": "1. Which container uses square brackets `[ ]`?",
            "options": "  a) List (The Toy Box)\n  b) Tuple (The Rule Book)",
            "answer": "a"
        },
        {
            "prompt": "2. Which container uses parentheses `( )`?",
            "options": "  a) List (The Toy Box)\n  b) Tuple (The Rule Book)",
            "answer": "b"
        },
        {
            "prompt": "3. If I have `foods = [\"pizza\", \"ice cream\"]`, can I add \"cookie\"?",
            "options": "  a) Yes\n  b) No",
            "answer": "a"
        },
        {
            "prompt": "4. If I have `birthday = (10, \"August\", 2015)`, can I change the day to 11?",
            "options": "  a) Yes\n  b) No",
            "answer": "b"
        },
        {
            "prompt": "5. Which one is the LIST (Toy Box)?",
            "options": "  a) (1, 2, 3)\n  b) [1, 2, 3]",
            "answer": "b"
        },
        {
            "prompt": "6. Which one is the TUPLE (Rule Book)?",
            "options": "  a) (\"cat\", \"dog\")\n  b) [\"cat\", \"dog\"]",
            "answer": "a"
        },
        {
            "prompt": "7. How do you get the *first* item (\"red\") from `colors = [\"red\", \"green\"]`?",
            "options": "  a) colors[0]\n  b) colors[1]\n  c) colors.first()",
            "answer": "a"
        },
        {
            "prompt": "8. How do you add the item \"apple\" to this list: `fruits = [\"banana\"]`?",
            "options": "  a) fruits.add(\"apple\")\n  b) fruits.append(\"apple\")\n  c) fruits[1] = \"apple\"",
            "answer": "b"
        },
        {
            "prompt": "9. How do you find the *number* of items in this list: `pets = [\"dog\", \"cat\", \"fish\"]`?",
            "options": "  a) len(pets)\n  b) pets.count()\n  c) number(pets)",
            "answer": "a"
        },
        {
            "prompt": "10. Can you use `.append()` to add a new rule to a tuple 'Rule Book'?",
            "options": "  a) Yes, tuples can grow.\n  b) No, tuples are immutable (can't be changed).",
            "answer": "b"
        },
        {
            "prompt": "11. What code removes the *last* item from a list: `my_list = [1, 2, 3]`?",
            "options": "  a) my_list.remove_last()\n  b) my_list.pop()\n  c) my_list.delete()",
            "answer": "b"
        },
        {
            "prompt": "12. How do you check if \"apple\" is *inside* this list: `fruits = [\"pear\", \"apple\", \"kiwi\"]`?",
            "options": "  a) \"apple\" in fruits\n  b) fruits.contains(\"apple\")\n  c) find(\"apple\", fruits)",
            "answer": "a"
        },
        {
            "prompt": "13. What does this code print: `print(\"dog\" in (\"cat\", \"dog\", \"fish\"))`?",
            "options": "  a) dog\n  b) True\n  c) False",
            "answer": "b"
        },
        {
            "prompt": "14. How can you find how many times \"red\" appears in this tuple: `colors = (\"red\", \"green\", \"red\", \"blue\")`?",
            "options": "  a) colors.find(\"red\")\n  b) len(colors, \"red\")\n  c) colors.count(\"red\")",
            "answer": "c"
        },
        {
            "prompt": "15. What happens if you add two lists together like this: `[1, 2] + [3, 4]`?",
            "options": "  a) It makes a new list: [1, 2, 3, 4]\n  b) It causes an error\n  c) It makes a nested list: [[1, 2], [3, 4]]",
            "answer": "a"
        }
    ]
    score = 0
    for q in questions:
        cool_print("\n" + q["prompt"])
        cool_print(q["options"])
        
        # Get user answer
        answer = input("Your answer: ").lower().strip()
        
        # Check answer
        if answer == q["answer"]:
            cool_print("  Correct! 🎉 You're a Python star! 🌟")
            score += 1
        else:
            cool_print(f"  Not quite! The correct answer was '{q['answer']}'. Keep going!")
        
        time.sleep(1)
    print_header("Quiz Results")
    cool_print(f"You got {score} out of {len(questions)} correct!")
    if score == len(questions):
        cool_print("Wow! A perfect score! You're a list and tuple expert! 🏆")
    elif score > len(questions) // 2:
        cool_print("Great job! You're learning so much!")
    else:
        cool_print("Good try! Keep practicing and you'll be an expert in no time!")
def run_task():
    """Runs the interactive coding task."""
    print_header("Part 2: Your Coding Mission")
    
    # --- Step 1: The List (Toy Box) ---
    cool_print("Let's make your very own LIST (Toy Box)!")
    game1 = input("What's one of your favorite games or movies? ")
    game2 = input("What's another one? ")
    
    my_games = [game1, game2]
    cool_print(f"\nAwesome! Here is your list: {my_games}")
    time.sleep(1)
    cool_print("\nNow, let's ADD one more item to your 'Toy Box'. (This is `.append()`)")
    game3 = input("Name one more game or movie to add: ")
    
    my_games.append(game3) # This is the key list method
    
    cool_print("...Adding to the list...")
    time.sleep(1)
    cool_print(f"✅ Success! Your list is now: {my_games}")
    cool_print("See? We changed the list! Easy!")
    
    time.sleep(2)
    
    cool_print(f"\nBy the way, you have {len(my_games)} items in your list. (We found that with `len()`)")
    
    time.sleep(2)
    # --- Step 2: The Tuple (Rule Book) ---
    cool_print("\n" + "-" * 30)
    cool_print("Now let's make a TUPLE (The Rule Book)!")
    month1 = input("What's one of your favorite months? ")
    month2 = input("What's another favorite month? ")
    
    best_months = (month1, month2)
    cool_print(f"\nGreat! Here is your tuple: {best_months}")
    time.sleep(1)
    cool_print("\nNow, let's TRY to change the first month to 'July'.")
    cool_print("Watch what happens... 🧐")
    time.sleep(2)
    
    try:
        # This line will cause an error on purpose!
        best_months[0] = "July"
        cool_print("Wait, what? It... changed?") # This shouldn't be printed
    except TypeError:
        # This is what we expect!
        cool_print("\n💥 WHOA! Python stopped us! It gave a 'TypeError'!")
        cool_print("That's because a tuple is a 'Rule Book' 📜.")
        cool_print("Once you make it, you CAN'T change it!")
        cool_print("You just learned why tuples are special!")
    time.sleep(1)
def main():
    """Main function to run the quiz and task."""
    cool_print("========================================")
    cool_print("   Welcome to the Python Adventure! 🐍")
    cool_print("========================================")
    cool_print("Your mission: Learn about Lists and Tuples!")
    cool_print("\nLists `[]` are like Toy Boxes 🧸 (you can change them).")
    cool_print("Tuples `()` are like Rule Books 📜 (you CANNOT change them).")
    
    # Run the quiz
    run_quiz()
    
    # Give a short break
    time.sleep(2)
    
    # Run the task
    run_task()
    
    # All done!
    print_header("Mission Complete!")
    cool_print("You've mastered lists and tuples. Amazing job, coder!")
    cool_print("========================================")
# Run the whole adventure!
if __name__ == "__main__":
    main()



