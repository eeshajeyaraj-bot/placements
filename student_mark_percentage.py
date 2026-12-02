marks = float(input())
total = float(input())

if total > 0:
    percent = (marks / total) * 100
    print(f"Percentage = {percent:.2f}%")
else:
    print("Invalid")
