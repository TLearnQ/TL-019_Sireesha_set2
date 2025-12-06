marks_list = [45, 67, 89, 23, 56]

for i, marks in enumerate(marks_list):
    avg = marks 
    if avg < 50:
        label = "Failing"
    elif avg < 65:
        label = "At Risk"
    elif avg < 80:
        label = "On Track"
    else:
        label = "Excellent"
    print(f"Student {i+1}: Marks={avg}, Label={label}")