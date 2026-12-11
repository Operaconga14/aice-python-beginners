cohort = [
    {"name": "Zainab", "score": 88},
    {"name": "Chinedu", "score": 92},
    {"name": "Amaka", "score": 76},
    {"name": "Tunde", "score": 85},
    {"name": "Bola", "score": 95},
]

total_score = 0
for person in cohort:
        total_score += person["score"]

        average_score = total_score / len(cohort)

        sorted_cohort = sorted(cohort, key=lambda person: person["name"])

        print("--- Cohort Analysis ---")
        print(f"Total Score: {total_score}")
        print(f"Average Score: {average_score:.2f}\n")

        print("--- Sorted Names ---")
        for person in sorted_cohort:
                print(f"{person['name']}: {person['score']}")
