import pandas as pd
import sqlite3
import os

# Connect DB
conn = sqlite3.connect("medical.db")

records = []

data_path = "data"

# ---------------- AUTO DATA LOADER ----------------
for file in os.listdir(data_path):

    file_path = os.path.join(data_path, file)

    # ---------- ONLY CSV FILES ----------
    if file.endswith(".csv"):

        print(f"Processing: {file}")
        df = pd.read_csv(file_path)

        # ---------------- 1. SYMPTOMS DATASET ----------------
        if "symptom" in file.lower():
            for _, row in df.iterrows():
                symptoms = []

                if str(row.get('Fever')).lower() == "yes":
                    symptoms.append("fever")
                if str(row.get('Cough')).lower() == "yes":
                    symptoms.append("cough")
                if str(row.get('Fatigue')).lower() == "yes":
                    symptoms.append("fatigue")

                symptom_text = ", ".join(symptoms) if symptoms else "general symptoms"

                records.append({
                    "Disease": row.get('Disease', "Unknown"),
                    "Symptoms": symptom_text,
                    "Description": f"{row.get('Disease', 'This disease')} has symptoms like {symptom_text}.",
                    "Treatment": "Consult a healthcare professional."
                })

        # ---------------- 2. HEART DATASET ----------------
        elif "heart" in file.lower():
            for _, row in df.iterrows():
                symptoms = []

                if row.get('cp', 0) > 0:
                    symptoms.append("chest pain")
                if row.get('thalach', 0) < 120:
                    symptoms.append("fatigue")
                if row.get('trestbps', 0) > 140:
                    symptoms.append("high blood pressure")

                symptom_text = ", ".join(symptoms) if symptoms else "heart-related symptoms"

                records.append({
                    "Disease": "Heart Disease",
                    "Symptoms": symptom_text,
                    "Description": f"Heart disease affects the heart and may include {symptom_text}.",
                    "Treatment": "Lifestyle changes, medication, and monitoring."
                })

        # ---------------- 3. DIABETES DATASET ----------------
        elif "diabetes" in file.lower():
            for _, row in df.iterrows():
                symptoms = []

                if row.get('Glucose', 0) > 120:
                    symptoms.append("high blood sugar")
                if row.get('BMI', 0) > 30:
                    symptoms.append("obesity")
                if row.get('Age', 0) > 45:
                    symptoms.append("fatigue")

                symptom_text = ", ".join(symptoms) if symptoms else "blood sugar imbalance"

                records.append({
                    "Disease": "Diabetes",
                    "Symptoms": symptom_text,
                    "Description": f"Diabetes is a condition affecting blood sugar levels with symptoms like {symptom_text}.",
                    "Treatment": "Diet control, exercise, medication, and insulin if required."
                })

# ---------------- ADD IMPORTANT GENERAL CONDITIONS ----------------
records.append({
    "Disease": "Fever",
    "Symptoms": "high temperature, chills, sweating, headache",
    "Description": "Fever is a temporary increase in body temperature, usually due to infection.",
    "Treatment": "Rest, hydration, paracetamol, consult a doctor if severe."
})

records.append({
    "Disease": "Common Cold",
    "Symptoms": "cough, sneezing, sore throat, mild fever",
    "Description": "A viral infection affecting the upper respiratory tract.",
    "Treatment": "Rest, fluids, and over-the-counter medicines."
})

records.append({
    "Disease": "Cough",
    "Symptoms": "throat irritation, chest discomfort",
    "Description": "A reflex action to clear the airways.",
    "Treatment": "Cough syrups, hydration, rest."
})

# ---------------- FINAL DATABASE ----------------
df_final = pd.DataFrame(records)

df_final.to_sql("medical_knowledge", conn, if_exists="replace", index=False)

print("✅ Knowledge base created successfully!")
print(f"Total records inserted: {len(df_final)}")

conn.close()