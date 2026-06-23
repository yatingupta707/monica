import pymysql
import numpy as np
import pickle
import os
from sklearn.linear_model import LogisticRegression

# 1. Connect to Monica DB
conn = pymysql.connect(
    host='localhost',
    user='root',
    passwd='',
    db='monica'
)

cursor = conn.cursor()

# 2. Pull all contacts with basic data
cursor.execute("""
    SELECT id, listed, can_be_deleted
    FROM contacts
    WHERE deleted_at IS NULL
""")

rows = cursor.fetchall()
conn.close()

# 3. Build simple dataset
contact_ids = [row[0] for row in rows]
features = np.array([[row[1], row[2]] for row in rows])  # listed, can_be_deleted
labels = np.array([row[1] for row in rows])  # listed = 1 active, 0 inactive

# 4. Train model
model = LogisticRegression(random_state=42)
model.fit(features, labels)
print("✅ Model trained successfully")

# 5. Score all contacts
scores = model.predict_proba(features)[:, 1]

# 6. Save model
os.makedirs('storage/app/models', exist_ok=True)
pickle.dump(model, open('storage/app/models/contact_score_model.pkl', 'wb'))
print("✅ Model saved to storage/app/models/contact_score_model.pkl")

# 7. Print sample scores
for i in range(min(5, len(contact_ids))):
    print(f"Contact {contact_ids[i]}: score = {scores[i]:.4f}")