import pandas as pd

df = pd.read_csv("D:\\ai&ml lab var\\00009\\buy_computer.csv")

features = ['age', 'income', 'student', 'credit_rating']
target = 'buys_computer'

class_probs = df[target].value_counts(normalize=True).to_dict()

conditional_probs = {}

for feature in features:
    conditional_probs[feature] = {}
    for value in df[feature].unique():
        conditional_probs[feature][value] = {}
        for c in df[target].unique():
            subset = df[df[target] == c]
            prob = (len(subset[subset[feature] == value]) + 1) / (len(subset) + len(df[feature].unique()))
            conditional_probs[feature][value][c] = prob

def predict(sample):
    probs = {}
    for c in class_probs:
  
        probs[c] = class_probs[c]
   
        for feature in features:
            value = sample[feature]
            probs[c] *= conditional_probs[feature].get(value, {}).get(c, 1e-6)
    return max(probs, key=probs.get)

print("Please enter the attributes for the new sample.")

new_sample = {}

for feature in features:
    options = df[feature].unique()
    options_str = ", ".join(options)
    while True:
        val = input(f"{feature} ({options_str}): ").strip()
        if val in options:
            new_sample[feature] = val
            break
        else:
            print(f"Invalid input. Please enter one of: {options_str}")

result = predict(new_sample)
print("\nNew sample:", new_sample)
print("Predicted class for new sample:", result)
