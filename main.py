from transformers import pipeline

# Load the AI model
classifier = pipeline("sentiment-analysis")

# Ask the user for input
text = input("Enter a sentence: ")

# Get the prediction
result = classifier(text)

# Display the result
print("\nResult")
print("Sentiment :", result[0]["label"])
print("Confidence:", round(result[0]["score"] * 100, 2), "%")