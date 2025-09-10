def student_grades(grades):
    # Find the maximum value
    max_val = max(grades)
    min_val = min(grades)

    # Range of values
    range_of_elements = max_val - min_val + 1

    # Initialize count array
    count = [0] * range_of_elements

    # Output array
    output = [0] * len(grades)

    # Count occurrences of each element
    for num in grades:
        count[num - min_val] += 1

    # Update count array to store cumulative counts
    for i in range(1, len(count)):
        count[i] += count[i - 1]

    # Build the output array
    for num in reversed(grades):
        output[count[num - min_val] - 1] = num
        count[num - min_val] -= 1

    return output


# Output
grades = [83, 83, 85, 91, 91, 91]
print("Student's grades:", grades)
sorted_grades = student_grades(grades)
print("Sorted grades:", sorted_grades)

