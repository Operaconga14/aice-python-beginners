scores = [50, 60, 70, 80, 90, 100]
passed = 0
failed = 0

for score in scores:
    print(f"Score: {score}")
    
    if score >= 90:
        print("Grade: A")
        passed +=1
    elif score >= 80:
        print("Grade: B")
        passed += 1
    elif score >= 70:
        print("Grade: C")
        passed +=1 
    elif score >= 60:
        print("Grade: D")
        passed += 1
    else:
        print("Grade: F")
        failed += 1
        
        
print(f"Sum: {len(scores)}")
# average = sum(scores) / len(scores)
# print(f"Average: {average}")
# print(f"Total Passed: {passed}")
# print(f"Total Failed: {failed}")
