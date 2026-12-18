from collections import defaultdict, Counter

# Read dataset
with open("dataset.txt", "r") as file:
    sentences = file.readlines()

# Create prediction model
model = defaultdict(Counter)

for sentence in sentences:
    words = sentence.lower().split()

    for i in range(len(words) - 1):
        model[words[i]][words[i + 1]] += 1

# Prediction function
def predict_next_word(sentence):
    words = sentence.lower().split()

    if not words:
        return "Please enter a sentence"

    last_word = words[-1]

    if last_word in model:
        return model[last_word].most_common(1)[0][0]

    return "No prediction found"

# Main program
print("================================")
print("   NEXT WORD PREDICTION SYSTEM")
print("================================")

while True:
    sentence = input("\nEnter a sentence (or type exit): ")

    if sentence.lower() == "exit":
        break

    next_word = predict_next_word(sentence)

    print("Predicted Next Word:", next_word)

    if next_word != "No prediction found" and next_word != "Please enter a sentence":
        print("Completed Sentence:", sentence, next_word)

print("\nThank you!")