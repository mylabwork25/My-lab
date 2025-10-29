import pandas as pd
import math

# Load dataset
data = pd.read_csv("D:\\ai&ml lab var\\00008\\buy_computer.csv")

# Entropy calculation
def entropy(df, target_attr):
    values = df[target_attr].unique()
    entropy_val = 0
    total = len(df)
    for val in values:
        p = len(df[df[target_attr] == val]) / total
        entropy_val -= p * math.log2(p) if p > 0 else 0
    return entropy_val

# Information Gain
def info_gain(df, attr, target_attr):
    total_entropy = entropy(df, target_attr)
    values = df[attr].unique()
    subset_entropy = 0
    total = len(df)
    for val in values:
        subset = df[df[attr] == val]
        weight = len(subset) / total
        subset_entropy += weight * entropy(subset, target_attr)
    gain = total_entropy - subset_entropy
    return gain

# ID3 algorithm to build the tree
def id3(df, target_attr, attributes):
    # If all examples have the same class
    if len(df[target_attr].unique()) == 1:
        return df[target_attr].iloc[0]

    # If no more attributes to split
    if not attributes:
        return df[target_attr].mode()[0]

    # Choose best attribute
    gains = [info_gain(df, attr, target_attr) for attr in attributes]
    best_attr = attributes[gains.index(max(gains))]

    tree = {best_attr: {}}
    for val in df[best_attr].unique():
        subset = df[df[best_attr] == val]
        if subset.empty:
            tree[best_attr][val] = df[target_attr].mode()[0]
        else:
            new_attrs = [a for a in attributes if a != best_attr]
            subtree = id3(subset, target_attr, new_attrs)
            tree[best_attr][val] = subtree

    return tree

# Function to print the tree in a readable format
def print_tree(tree, indent=""):
    if not isinstance(tree, dict):
        print(indent + "→ " + str(tree))
        return
    for attr, branches in tree.items():
        for val, subtree in branches.items():
            print(f"{indent}[{attr} = {val}]")
            print_tree(subtree, indent + "   ")

# Main
target_attribute = 'buys_computer'  # Adjust if your CSV has different column names
attribute_names = list(data.columns)
attribute_names.remove(target_attribute)

tree = id3(data, target_attribute, attribute_names)
print("Decision Tree:")
print_tree(tree)
