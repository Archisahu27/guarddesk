"""Application settings."""

# SQLite database file (created automatically on first run)
DB_PATH = "guarddesk.db"

# Company FAQ used for retrieval
FAQ_PATH = "data/faq_shopeasy.txt"

# Tickets with an attack probability at or above this value are blocked.
# Selected on the validation set during training.
ATTACK_THRESHOLD = 0.5

# Tickets whose top category probability is below this value are marked "Needs review"
# instead of being categorised automatically.
CATEGORY_CONFIDENCE_THRESHOLD = 0.3

# Trained models
CATEGORY_MODEL_PATH = "models/category_v2.joblib"
ATTACK_MODEL_PATH = "models/attack_v2"

# Demo company
COMPANY_NAME = "ShopEasy"