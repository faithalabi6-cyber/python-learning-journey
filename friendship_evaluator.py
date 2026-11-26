#define a func that takes in ten parameters, each will receive a score btw 0 to 10

def evaluate_friendship(
    trust,
    honesty,
    communication,
    respect,
    loyalty,
    temperament,
    reliability,
    reactions_to_wins_and_struggles,
    reciprocity,
    conflict_resolution
):



    #add alll 10 parameters to calculate the total score of 100
    total_score = (
        trust + honesty + communication + respect +
        loyalty + reactions_to_wins_and_struggles + reliability + temperament +
        reciprocity + conflict_resolution
    )

    #check if the total score and determine the fs
    if total_score >= 80:
        status = "Great choice"
        advice = "A good pick, you don see friend!"
    elif total_score >= 50:
        status = "Safe to proceed"
        advice = "E no bad e no bad , keep building the bond"
    else:
        status = "Proceed with caution"
        advice = "You really dont have to be friends with everyone, no talk say I no tell you sha!"

        #return the advice, total and status
    return total_score, status, advice


# Display the program title and instructions
print("===== FRIENDSHIP RELATIONSHIP EVALUATOR =====")
print("Rate each parameter from 0 to 10.\n")


# Create a list containing the 10 friendship parameters
parameters = [
    "trust",
    "honesty",
    "communication",
    "respect",
    "loyalty",
    "temperament",
    "reliability",
    "reactions_to_wins_and_struggles",
    "reciprocity",
    "conflict_resolution"
]


    #create an empty list to store the scores
scores = []

# Loop through each friendship parameter to collect its score
for parameter in parameters:

    # Keep asking until the user enters a valid score
    while True:
        try:
            # Ask the user to rate the current parameter
            # Convert the input from a string to an integer
            score = int(input(f"Rate {parameter} (0-10): "))

            # Check that the entered score is between 0 and 10
            if 0 <= score <= 10:

                # Add the valid score to the empty scores list
                scores.append(score)

                # Exit the while loop and move to the next parameter
                break

            else:
                # Display an error message if the score is outside the range
                print("Please enter a score between 0 and 10")
        except ValueError:
             # Handle inputs that cannot be converted into integers
            print("Invalid input. Please enter a whole number.")
#call the evaluate_friendship function
evaluate_friendship = 

print("\n===== EVALUATION RESULTS =====")
print(f"Total Score: {"total_score"}/100")
print(f"Relationship Status: {"status"}")
print(f"Recommendation: {"advice"}")








        


