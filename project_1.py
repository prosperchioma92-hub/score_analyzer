#B41
"""
Student Score Analyzer — Week 1 Project
Asks for three test scores, calculates the average,
and determines pass or fail.
"""
def get_score(prompt) :
    """
    Ask the user for a valid score between 0 and 100.
    Keeps asking until a valid number is entered.
     """
    while True:
        try:
            score = float(input(prompt)) # try to convert to float
            if 0 <= score <= 100:
                return score # valid — return it
            else:
                print("Score must be between 0 and 100. Try again.")
        except ValueError:
            print("Please enter a valid number.")
def main():
    print("=== Student Score Analyzer ===")

    while True:
        # collect three scores
        score1 = get_score("Enter score 1 (0-100): ")
        score2 = get_score("Enter score 2 (0-100): ") # score 2
        score3 = get_score("Enter score 3 (0-100): ")  # score 3
        
        # calculate the average
        average = (score1 +score2 + score3) / 3
        
        #determine pass or fail (average >= 50)
        result = "PASSED" if average >=50 else "FAILED"
        
        #print the formatted summary
        print("\n--- Result Summary ---")
        print(f"   score1 : {score1:.1f}")
        print(f"   score2 : {score2:.1f}")
        print(f"   score3 : {score3:.1f}")
        print(f"   Average : {average:.2f}")
        print(f" Result : {result}")
        print("--------------------")
        
        # BONUS: wrap everything in a while loop for multiple students(Ask another student)
        another = input("\nAnother student? (y/b=n):").strip().lower()
        if another != "y":
            print("End")
            break

if __name__ == "__main__":
    main()