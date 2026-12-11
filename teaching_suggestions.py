
print("\n--- TEACHING RECOMMENDATION ENGINE ---")

# Get classroom activity score
score = int(input("Enter the engagement score (0-100): "))

if score >= 70:
    print("\nClassroom Activity: High")
    print("Suggestion: Continue the current teaching method.")
    print("Recommendation: Encourage student participation.")

elif score >= 40:
    print("\nClassroom Activity: Moderate")
    print("Suggestion: Include interactive activities.")
    print("Recommendation: Ask questions and conduct discussions.")

else:
    print("\nClassroom Activity: Low")
    print("Suggestion: Make the lesson more interactive.")
    print("Recommendation: Use examples, videos and short breaks.")

print("\nTeaching Suggestions Generated Successfully!")
