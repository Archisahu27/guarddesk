"""
config.py - Project ki saari settings ek jagah.
Koi path ya number badalna ho toh sirf yahan badlo, baaki code mein nahi.
"""

# Database file (SQLite) - pehli baar app chalne pe apne aap ban jaayegi
DB_PATH = "guarddesk.db"

# Company ki FAQ file (Week 11 mein banayenge). Company badalni ho toh sirf ye line badlo.
FAQ_PATH = "data/faq_shopeasy.txt"

# Attack detector ka threshold: is score se upar ticket BLOCK hoga.
# Colab Notebook 3 (attack_v2) ke validation set pe chuna gaya.
ATTACK_THRESHOLD = 0.5

# Trained models ke path (Colab se download karke models/ folder mein rakhe)
CATEGORY_MODEL_PATH = "models/category_v1.joblib"
ATTACK_MODEL_PATH = "models/attack_v2"

# Sample company ka naam (demo ke liye)
COMPANY_NAME = "ShopEasy"
