# OMOLARA RELATIONSHIP EVALUATOR

# We will make use of getpass to hide the password characters
#getpass is a python module we imported to get the owner's password hidden while typing
import os
from getpass import getpass
from dotenv import load_dotenv

load_dotenv()

OWNER_PASSWORD = os.getenv("OWNER_PASSWORD")

print("Password loaded:", OWNER_PASSWORD is not None)




#we create a welcome function that prints and how we want our program to work

def welcome_user():
    #the *55 is us telling the = to be printed in 55 times
    print("=" * 55)
    print("       WELCOME TO OMOLARA'S RELATIONSHIP EVALUATOR")
    print("=" * 55)

    print("\nHello and welcome!")
    print("\nThis application is designed to help evaluate")
    print("relationships based on important qualities and")
    print("behaviours.")

    print("\nYou will evaluate 10 relationship parameters")
    print("using a scoring system of 0 to 10.")

    print("\nPlease answer all questions honestly.")
    print("\nThank you for choosing Omolara Relationship Evaluator!")
    print("=" * 55)



#collect user score from allthe parameters
def collect_scores():


#we created empty dictionary cos we want to save our parameters as keyand scores as its value
    scores = {}

#list to store all parameters
    parameters = [
        "Trust",
        "Honesty and Transparency",
        "Effective Communication",
        "Physical Appearance",
        "Emotional Maturity",
        "Consistency",
        "Support and Encouragement",
        "Goofiness/Playfulness",
        "Caring",
        "Conflict Resolution"
    ]
#we lkoop through each parameter in the parameters
    for parameter in parameters:


#to get the user valid score
        while True:
            try:
                score = int(input(f"Rate {parameter} (0-10): "))

                if 0 <= score <= 10:
                    scores[parameter] = score
                    break

                else:
                    print("Please enter a score between 0 and 10.")

            except ValueError:
                print("Invalid input. Please enter a whole number.")

    return scores

#func to evaluate relationship scores
def evaluate_relationship(scores):
    #add scores together and the values of the number from the dict
    total_score = sum(scores.values())
    return total_score


#uses total score to determine ethe status
def determine_status(total_score):

    if total_score >= 80:
        return "Great Choice"

    elif total_score >= 50:
        return "Safe to Proceed"

    else:
        return "Proceed with Caution"

#uses totaln score to generate advice

def generate_advice(total_score):

    if total_score >= 80:
        return "This relationship shows strong positive qualities. Still guide your heart no go looseguard."

    elif total_score >= 50:
        return "Not bad but still be at alert"

    else:
        return "You better run for your life, or else body go tell you!"



#set our passw


#
def authenticate_owner():

    password = getpass("Enter owner password: ")

    if password == OWNER_PASSWORD:
        print("Access granted!")

        return True

    else:
        print("Incorrect password. Access denied.")
        return False


#we call the functions in the order that we needed it
welcome_user()

relationship_scores = collect_scores()

total = evaluate_relationship(relationship_scores)

status = determine_status(total)

advice = generate_advice(total)


#this is displayed if the user enters correct password
print("\nOWNER ACCESS")

if authenticate_owner():

    print("\n" + "=" * 55)
    print("       RELATIONSHIP EVALUATION RESULT")
    print("=" * 55)

    print("Total Score:", total, "/ 100")
    print("Relationship Status:", status)
    print("Advice:", advice)

    print("=" * 55)








   # will work o
    #to make the evaluator a more detailed checker that passes the practical aspect

    
    #what exactly is your criteria for this evaluator


    #sodiq 4
    #samuel anthai 7
    #nifemi 6
    #favour 5
    #gabby 7
    #zay 7
    #samson 8
    

    