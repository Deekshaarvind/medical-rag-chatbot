import pandas as pd

df = pd.read_csv("data/diabetes.csv")

def check_diabetes():
    glucose = float(input("Enter Glucose Level: "))
    bmi = float(input("Enter BMI: "))

    if glucose > 125 and bmi > 30:
        print("\n⚠️ High risk of Diabetes")
    else:
        print("\n✅ Low risk of Diabetes")

check_diabetes()