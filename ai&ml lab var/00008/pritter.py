import pandas as pd
import math

# Load dataset
data = pd.read_csv("D:\\ai&ml lab var\\00008\\buy_computer.csv")
data.columns = data.columns.str.strip()  # Clean column names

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

# ID3 algorithm
def id3(df, target_attr, attributes):
    # All examples have the same class
    if len(df[target_attr].unique()) == 1:
        return df[target_attr].iloc[0]

    # No more attributes
    if not attributes:
        return df[target_attr].mode()[0]

    # Best attribute selection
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

# Enhanced tree printing with visual indentation
def print_tree(tree, indent="", is_last=True):
    if not isinstance(tree, dict):
        leaf_display = f"✅ yes" if tree == 'yes' else f"❌ no"
        print(indent + ("└── " if is_last else "├── ") + leaf_display)
        return

    for idx, (attr, branches) in enumerate(tree.items()):
        keys = list(branches.keys())
        for i, val in enumerate(keys):
            is_branch_last = (i == len(keys) - 1)
            connector = "└── " if is_branch_last else "├── "
            print(indent + connector + f"[{attr} = {val}]")
            new_indent = indent + ("    " if is_branch_last else "│   ")
            print_tree(branches[val], new_indent, is_last=is_branch_last)

# Main
target_attribute = 'buys_computer'  # Change if your CSV has a different label
attribute_names = list(data.columns)
attribute_names.remove(target_attribute)

# Build and print tree
decision_tree = id3(data, target_attribute, attribute_names)
print("📊 Decision Tree:")
print_tree(decision_tree)
              