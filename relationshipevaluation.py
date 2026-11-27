import getpass as gp
import sys

qualities = ["trust", "communication", "physical attractiveness", "hygiene", "chemistry", "emotional support", "humor", "intentionality", "financial responsibility", "shared values"]
questions = [
    "How much do you trust your partner?",
    "How well does your partner communicate with you?",
    "How physically attracted are you to your partner?",
    "How would you rate your partner's personal hygiene?",
    "How strong is the chemistry between you two?",
    "How emotionally supportive is your partner?",
    "How often does your partner make you laugh?", 
    "How intentional is your partner about the relationship?",
    "How responsible is your partner with money?",
    "How well do your values and future goals align?"
]
def welcome_message():
    print("=" * 45)
    print("         ❤️  MS.ZYEE'S ❤️")
    print("     ROMANTIC RELATIONSHIP EVALUATOR")
    print("=" * 45)


    print("\nWelcome to ms.zyee's Love Checker! 🥰")
    print("\n")
    print("Ever wondered how well your partner")
    print("actually ticks the boxes? 👀")


    print("\nThis evaluator will help you rate your")
    print("relationship across 10 important qualities.")

    print("\nBe honest with your ratings...")
    print("No cheating! Your score might expose you. 😂")

    print("\nRating Guide: ")
    print("1 - 3 = Poor")
    print("4 - 6 = Average")
    print("7 - 8 = Good")
    print("9 - 10 = Excellent")

    print("=" * 50)

def collect_scores():
    scores = []

    for index in range(len(qualities)):
        question = questions[index]


        while True:
            try: 
                rating = int(input(f"{question} (1-10): "))
                if 1 <= rating <= 10:
                    scores.append(rating)
                    break
                else:
                    print("Invalid rating! Please enter number 1 - 10")
            except ValueError:
                print("Invalid input! Please enter a valid number")
    return scores

def calculate_score(scores):
    total_score = 0
    for score in scores:
        total_score += score
    return total_score

def calculate_percentage(total_score):
    percentage = (total_score / 100) * 100
    return percentage

def identify_strengths_and_weaknesses(scores):
    highest_score = scores[0]
    lowest_score = scores[0]

    strongest_quality = qualities[0]
    weakest_quality = qualities[0]

    for index in range(len(scores)):
        if scores[index] > highest_score:
            highest_score = scores[index]
            strongest_quality = qualities[index]

        if scores[index] < lowest_score:
            lowest_score = scores[index]
            weakest_quality = qualities[index]

    print("\n🏆 STRONGEST QUALITY")
    print(f"{strongest_quality.title()} - {highest_score}/10")

    print("\n🚩 WEAKEST QUALITY")
    print(f"{weakest_quality.title()} - {lowest_score}/10")
    
def evaluate_relationship(total_score):
    if total_score >= 75:
        return "Great choice!"
    elif total_score >= 50:
        return "Proceed with caution."
    else:
        return "Reconsider this relationship!!!"

def display_result(total_score, result, scores, percentage):
    print("\n" + "=" * 50)
    print("         ❤️  YOUR RESULTS ❤️")
    print("=" * 50) 

    print('''
        YOUR RELATIONSHIP SCOREBOARD''')
    print("-" * 50)

    for index in range(len(qualities)):
        quality = qualities[index]
        score = scores[index]

        print(f"{quality.title():<30} {score}/10")

    print("-" * 50)
    print(f"Total score: {total_score}/100")
    print(f"Relationship percentage: {percentage:.0f}%")
    print(f"Evaluation: {result}")

    print("=" * 50)

admin_pass = gp.getpass('Enter password: ')


def main():
    welcome_message()
    
    again = "yes"

    while again == "yes":

        scores = collect_scores()
        total_score = calculate_score(scores)
        percentage = calculate_percentage(total_score)
        result = evaluate_relationship(total_score)
    
        pass_trials = 0
    
        while pass_trials < 3:
            confirm_pass = gp.getpass("Enter password: ")
    
            if confirm_pass == admin_pass:
                print("Access granted! ❤️")
                break
            else:
                pass_trials += 1
                print("Invalid password!")
    
        if pass_trials == 3:
            print("Too many attempts. Exiting program.")
            sys.exit()
    

        display_result(total_score, result, scores, percentage)
        identify_strengths_and_weaknesses(scores)

        again = input(
            "\nWould you like to evaluate again? (yes/no): "
        ).strip().lower()

        while again != "yes" and again != "no":
            print("Invalid response! Please enter yes or no.")
            again = input(
                "\nWould you like to evaluate again? (yes/no): "
            ).strip().lower()

    print("\nThank you for using MS.ZYEE'S Love Checker! ❤️")


main()


