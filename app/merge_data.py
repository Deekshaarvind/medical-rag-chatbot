import pandas as pd
import sqlite3

# Step 1: Load existing symptoms dataset
df1 = pd.read_csv("data/Disease_symptom_and_patient_profile_dataset.csv")

# Step 2: Load heart dataset
df2 = pd.read_csv("data/heart.csv")

# Step 3: Create a new formatted dataframe
df2_new = pd.DataFrame()

# Add standardized columns
df2_new['Disease'] = "Heart Disease"

# Since heart dataset doesn't have fever/cough → assign logical defaults
df2_new['Fever'] = "No"
df2_new['Cough'] = "No"
df2_new['Fatigue'] = "Yes"

# Add medical indicators
df2_new['Blood Pressure'] = "High"
df2_new['Cholesterol Level'] = "High"

# Step 4: Combine both datasets
combined = pd.concat([df1, df2_new], ignore_index=True)

# Step 5: Store in database
conn = sqlite3.connect("medical.db")
combined.to_sql("symptoms", conn, if_exists="replace", index=False)

print("✅ Data merged and stored in database!")

conn.close()