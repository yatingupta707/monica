import pymysql
import numpy as np
import pickle

# 1. Load saved model
model = pickle.load(open('storage/app/models/contact_score_model.pkl', 'rb'))
print("✅ Model loaded")

# 2. Connect to DB
conn = pymysql.connect(
    host='localhost',
    user='root',
    passwd='',
    db='monica'
)
cursor = conn.cursor()

# 3. Pull all contacts
cursor.execute("""
    SELECT id, listed, can_be_deleted
    FROM contacts
    WHERE deleted_at IS NULL
""")
rows = cursor.fetchall()

# 4. Score each contact and save
for row in rows:
    contact_id = row[0]
    features = np.array([[row[1], row[2]]])
    frequency_score = model.predict_proba(features)[0][1]

    cursor.execute("""
        INSERT INTO contact_scores (contact_id, frequency_score, final_score, created_at, updated_at)
        VALUES (%s, %s, %s, NOW(), NOW())
        ON DUPLICATE KEY UPDATE
            frequency_score = VALUES(frequency_score),
            final_score = VALUES(final_score),
            updated_at = NOW()
    """, (contact_id, frequency_score, frequency_score))
    
    print(f"Scored contact {contact_id}: {frequency_score:.4f}")

conn.commit()
conn.close()
print("✅ All scores saved to contact_scores table")