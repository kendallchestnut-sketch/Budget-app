# Kendall Chestnut
# Budget App

# STREAMLIT WEBSITE APPLICATION

import matplotlib.pyplot as plt
import streamlit as st
import math
import csv
import os
import pandas as pd

CSV_FILE = "purchases.csv"
default = {"School Supplies":100, "Hygiene":25, "Groceries":50, "Gas":75, "Emergency":100, "Subscriptions":15, "Clothing":25, "Fun":50}

# Handles category changes submit
def handle_cat_submit():
    # Handles cat changes
    for key, value in list(st.session_state.cats.items()):
        new_item = st.session_state[key]
        if new_item:
            st.session_state.cats[key] = new_item
    # Handles new cats
    new_cat = st.session_state["new_cat"]
    new_cat_amount = st.session_state["new_cat_amount"]
    if new_cat and new_cat_amount:
        st.session_state.cats[new_cat] = new_cat_amount
        st.session_state.spent[new_cat] = 0

# Handles erasing all categories
def handle_cat_erase():
    st.session_state.cats = {}
    st.session_state.remaining = {}
    st.session_state.spent = {}

# Handles resetting all categories to default settings
def handle_cat_default():
    st.session_state.cats = default.copy()
    st.session_state.remaining = default.copy()
    st.session_state.spent = {}
    keys = list(st.session_state.cats.keys())
    i = 0
    while i < len(keys):
        st.session_state.spent[keys[i]] = 0
        i += 1

def handle_cat_del():
    for key, value in list(st.session_state.cats.items()):
        if st.session_state[f"{key}_del"]:
            st.session_state.cats.pop(key, None)
            st.session_state.remaining.pop(key, None)
            st.session_state.spent.pop(key, None)

# Handles purchases submit
def write_purchase_to_csv(cat, amount, tag):
    file_exists = os.path.exists(CSV_FILE)
    with open(CSV_FILE, "a", newline="") as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(["category", "amount", "purchase"])  # header, written once
        writer.writerow([cat, amount, tag])

def handle_purchase_submit():
    cat = st.session_state["cat"]
    amount = st.session_state["amount"]
    tag = st.session_state["tag"]
    if cat and amount:
        st.session_state.spent[cat] += amount
        # Prints purchases to a csv file
        write_purchase_to_csv(cat, amount, tag)

if __name__ == "__main__":
    # Deletes the csv once at the start of each new session
    if "csv_reset" not in st.session_state:
        if os.path.exists(CSV_FILE):
            os.remove(CSV_FILE)
        st.session_state.csv_reset = True

    # Lists default spending categories and corresponding spending limit on initial run
    if "cats" not in st.session_state:
        st.session_state.cats = default.copy()
    if "remaining" not in st.session_state:
        st.session_state.remaining = default.copy()
    if "spent" not in st.session_state:
        st.session_state.spent = {}
    for key in st.session_state.cats.keys():
        if key not in st.session_state.spent:
            st.session_state.spent[key] = 0
        if key not in st.session_state.remaining:
            st.session_state.remaining[key] = st.session_state.cats[key]
    total = sum(st.session_state.cats.values())

    # Places category textboxes in streamlit and saves inputs
    with st.form("cats_form", enter_to_submit = False, clear_on_submit = True):
        st.write("Spending Categories")
        # Puts widgets for cats side-by-side
        col1, col2, col3, col4 = st.columns(4)
        midpoint = math.ceil(len(st.session_state.cats) / 2)
        # Iterates through cats and makes a number_input for each
        with col1:
            for key, value in list(st.session_state.cats.items())[:midpoint]:
                st.number_input(f"{key}: ${value}", key = f"{key}", step = 1, min_value = 0)
        # with col2:
        #     for key, value in list(st.session_state.cats.items())[:midpoint]:
        #         st.form_submit_button("Del", key = f"{key}_del", on_click = handle_cat_del)
        with col3:
            for key, value in list(st.session_state.cats.items())[midpoint:]:
                st.number_input(f"{key}: ${value}", key = f"{key}", step = 1, min_value = 0)
        # with col4:
        #     for key, value in list(st.session_state.cats.items())[midpoint:]:
        #         st.form_submit_button("Del", key = f"{key}_del", on_click = handle_cat_del)

        # Adds a way to input another category
        with col1:
            st.write("Enter new category here:")
            st.text_input("New category name:", key = "new_cat")
            st.number_input("Enter spending limit for new category:", key = "new_cat_amount", step = 1)
        # on_click sends each input along with its specific key to the specified function
        st.form_submit_button("Confirm Changes", on_click = handle_cat_submit)
        st.form_submit_button("Erase All Categories", on_click = handle_cat_erase)
        st.form_submit_button("Load Default Categories", on_click = handle_cat_default)

    # Places purchases form in streamlit
    with st.form("purchases_form", enter_to_submit = False, clear_on_submit = True):
        st.write("Enter purchases here:")
        col1, col2, col3 = st.columns(3)
        with col1:
            st.selectbox("Spending Category:", st.session_state.cats.keys(), key = "cat")
        with col2:
            st.number_input("Input Amount:", key = "amount", step = 1, min_value = 0)
        with col3:
            st.text_input("(Optional) What is this purchase?", key = "tag",)
        st.form_submit_button("Confirm Changes", on_click = handle_purchase_submit)

    if st.session_state.cats:
        # Creates bar chart
        st.write("Money Remaining:")
        plt.style.use("dark_background")
        fig, ax = plt.subplots()
        # Transparent Backgrounds
        fig.patch.set_alpha(0.0)
        ax.patch.set_alpha(0.0)
        # Sets and displays values
        for key in list(st.session_state.cats.keys()):
            st.session_state.remaining[key] = st.session_state.cats[key] - st.session_state.spent[key]
        ax.barh(st.session_state.cats.keys(), st.session_state.remaining.values(), color = "Mediumseagreen", height = 0.5, label = "Remaining")
        ax.barh(st.session_state.cats.keys(), st.session_state.spent.values(), left = st.session_state.remaining.values(), height = 0.5, color = "Tomato", label = "Spent")
        st.pyplot(fig)

        # Creates pie chart
        st.write("Percent of total budget:")
        plt.style.use("dark_background")
        fig, ax = plt.subplots()
        # Transparent Backgrounds
        fig.patch.set_alpha(0.0)
        ax.patch.set_alpha(0.0)
        # Displays values
        vals = list(int(x) for x in st.session_state.cats.values())
        percents = {}
        for i in st.session_state.cats:
            percents[i] = int(100 * st.session_state.cats[i] / total)
        labels = []
        for key in list(st.session_state.cats.keys()):
            labels.append(f"{key} ({percents[key]}%)")
        ax.pie(vals, labels = labels)
        st.pyplot(fig)
    else:
        st.write("No categories to display")

    if os.path.exists(CSV_FILE):
        with open(CSV_FILE) as f:
            st.download_button("Download purchases", f.read(), file_name="purchases.csv")

