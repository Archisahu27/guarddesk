"""
labels.py - Labels ka ek hi source. Colab notebook, synthetic data aur app, sab yahi naam use karenge.

Ye Bitext dataset ke asli category naam hain (Colab Notebook 1, Cell 6 ke value_counts se confirm).
"""

CATEGORIES = [
    "ACCOUNT",
    "CANCEL",
    "CONTACT",
    "DELIVERY",
    "FEEDBACK",
    "INVOICE",
    "ORDER",
    "PAYMENT",
    "REFUND",
    "SHIPPING",
    "SUBSCRIPTION",
]

PRIORITIES = ["HIGH", "MEDIUM", "LOW"]

# Ticket kahan se aaya
SOURCES = ["text", "voice"]

# Ticket ka status
STATUSES = ["Pending", "Approved", "Rejected", "Blocked"]

# Attack detector: 0 = safe, 1 = attack
SAFE = 0
ATTACK = 1
