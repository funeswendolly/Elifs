# print("CHALLENGE 1: GRADE CALCULATOR")
# print("-" * 40)
# print("Create a program that determines letter grades based on a numerical score.")
# print("Grading Scale:")
# print("  A: 93 or above")
# print("  A-: 90 or above")
# print("  B+: 87 or above")
# print("  B: 83 or above")
# print("  B-: 80 or above")
# print("  C+: 77 or above")
# print("  C: 73 or above")
# print("  C-: 70 or above")
# print("  D+: 67 or above")
# print("  D: 63 or above")
# print("  D-: 60 or above")
# print("  F:  well it's the only left hint hint else")
# print()

grade = int(input("Enter grade: "))

if grade >= 93:
    print("Grade: A")
    print("excellent!!")
elif grade >= 90:
    print("Grade: A-")
    print("Good Job!")
elif grade >= 87:
    print("Grade: B+")
    print("congratulations!")
elif grade >= 83:
    print("Grade: B")
    print("keep doing your best!")
elif grade >= 80:
    print ("grade:B-")
    print("bravo!")
elif grade >= 77:
    print("Grade: C+")
    print(" Bravo")
elif grade >= 73:
    print("Grade: C")
    print("do your best!")
elif grade >= 70:
    print("grade:C-")
    print( "you're going to upload your grades!")
elif grade >= 67:
    print("Grade: D+")
    print("oh come on!")
elif grade >= 63:
    print("Grade: D")
    print("lets do ir better!")
elif grade >= 60:
    print("Grade: D-")
    print("i know you can do it better!")

else:
    print("Grade: F")
    print("that's not your best, but you can trying again!")

# do not use nesting.  use if/elif/else

#
# print()
# print("CHALLENGE 2: WEATHER ADVISOR")
# print("-" * 40)
# print("Create a program that gives clothing advice based on weather conditions.")
# print("Rules:")
# print("  If temperature > 75 AND not raining: 'Wear shorts and a t-shirt!'")
# print("  If temperature <= 32 OR snowing: 'Wear a heavy coat and boots!'")
# print("  Otherwise: 'Dress comfortably!'")
# print()

# do not use nesting.  use if/elif/else


Temperature = int(input("Enter temperature: "))

if Temperature > 75:
    is_raining = False
    is_snowing = False
    print("Wear a shorts and a t-shirt!")

elif Temperature <= 32:
    is_raining = True
    Is_snowing = True
    print("Wear a heavy coat and an boats!")

else:
    print ("dress comfortably")