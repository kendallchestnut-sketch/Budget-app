# Kendall Chestnut
# Budget App

# INITIAL FILE NOT FOR STREAMLIT

import matplotlib.pyplot as plt

# Lists spending categories and corresponding spending limit
cats = {"school supplies":100, "hygiene":25, "groceries":50, "gas":75, "emergency":100, "subscriptions":15, "clothing":25, "fun":50}
# cats = {}
remaining = {}
spent = {}
possible_actions = ("categories", "purchases")

# Handles action misinputs
action = ""

while True:
    action = input().lower()
    if action not in possible_actions:
        print("Invalid action")
    else:
        break

# Takes inputs for categories and amounts
if action.lower() == "categories":
    print("Enter categories and $ amount, seperated by comma")
    print("E.g. Groceries,50")
    print("Type 'Done' when finished")
while action.lower() == "categories":
    cat = input().split(",")

    if cat == ["Done"] or cat == ["done"]:
        action = "purchases"
        break

    cats[cat[0].lower()] = int(cat[1])

for i in cats:
    spent[i] = 0

# Takes inputs for items (cat, $amount)
remaining = cats.copy()

print("Enter purchases with category and $ amount, seperated by comma")
print("E.g. Groceries,25")
print("Type 'plot' to view budget visual")
while action.lower() == "purchases":
    purchase = input().split(",")

    if purchase == ["plot"]:
        break

    if purchase[0].lower() in cats:
        remaining[purchase[0].lower()] -= int(purchase[1])
        spent[purchase[0].lower()] += int(purchase[1])

#Creates Visual
fig, ax = plt.subplots()
ax.barh(cats.keys(), remaining.values(), color = "Mediumseagreen", height = 0.5, label = "Remaining")
ax.barh(cats.keys(), spent.values(), left = remaining.values(), height = 0.5, color = "Salmon", label = "Spent")
plt.show()