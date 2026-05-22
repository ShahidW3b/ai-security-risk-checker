# AI Security Risk Checker
# Beginner cybersecurity prototype inspired by research on AI Vulnerabilities

print("--AI Security Risk Checker--")


total_score = 0
adversarial_score = 0
poisoning_score = 0
monitoring_score = 0

questions = [
    ("DO you filter user input? ", "adversarial", 0, 2),
    ("Do you validate training data? ","poisoning", 0, 3),
    ("Can external user upload data? ","poisoning", 3, 0),
    ("Do you Monitor abnormal model behavior? ","monitoring", 2, 0),
    ("Do you test against Adversarial prompts? ", "adversarial", 0, 3),
    ("Do you have access control?", "poisoning", 0, 4),
    ("Do you log suspicious activity?", "monitoring", 2, 0),
]

for question, category, yes_points, no_points in questions:

    answer = input(question + "yes /no: ").lower()
    if answer == "yes":
        points = yes_points
    else:
        points = no_points

    while answer != "yes" and answer != "no": 
        print("wrong input!")
        answer = input(question + "yes/ no: ").lower()
        

    total_score +=points

    if category == "adversarial":
        adversarial_score +=points

    elif category == "poisoning":
        poisoning_score +=points

    elif category == "monitoring":
        monitoring_score +=points

print("\nYour risk score is: ", total_score)

print("Adversarial score: ", adversarial_score)
print("Poisoning score: ", poisoning_score)
print("Monitoring Score: ", monitoring_score)


if adversarial_score >=6:
    print("- Improve input filtering and adversarial prompt testing.")
if poisoning_score >=4:
    print("- Validate training data and restrict external data uploads.")
if monitoring_score >=3:
    print("- Add behavior monitoring and suspicious activity logging.")