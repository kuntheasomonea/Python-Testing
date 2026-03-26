print("==========Welcome To The Mad Libs Game========")
 
noun = input("Enter your Noun: ")
adjective = input("Enter the Adjective: ")
verb = input("Enter your Verb: ")
place = input("Enter your place")
food = input("Enter your food: ")

print("\nHere is your funny story:\n")

story = f"""
one day,a {adjective} {noun} went to the {place} to {verb}.
Everyone was surorised because the {noun} was eating {food} while doing it.
It become the funniset moment ever!"""

print(story)