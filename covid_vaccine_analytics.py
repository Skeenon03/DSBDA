import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import warnings

# Suppress warnings for clean output
warnings.filterwarnings('ignore')

def run_mini_project():
    print("="*60)
    print("      COVID-19 VACCINE STATEWISE ANALYTICS - INDIA")
    print("="*60)

    # 1. Load the dataset
    try:
        df = pd.read_csv("covid_vaccine_statewise.csv")
        print("\n[SUCCESS] Loaded 'covid_vaccine_statewise.csv' from the local directory.")
    except FileNotFoundError:
        print("\n[INFO] 'covid_vaccine_statewise.csv' not found. Creating sample data for demonstration...")
        # Fallback to demo data if the file is missing
        states = ["Maharashtra", "Uttar Pradesh", "Karnataka", "Tamil Nadu", "Gujarat", "Delhi", "Kerala"]
        data = []
        for state in states:
            d1 = np.random.randint(5000000, 20000000)
            d2 = int(d1 * 0.75)
            male = int((d1 + d2) * 0.52)
            female = (d1 + d2) - male
            data.append({
                "State": state,
                "First Dose Administered": d1,
                "Second Dose Administered": d2,
                "Male(Individuals Vaccinated)": male,
                "Female(Individuals Vaccinated)": female,
                "Updated On": "2021-08-15"
            })
        df = pd.DataFrame(data)

    # Convert numeric columns and handle missing values
    numeric_cols = ['First Dose Administered', 'Second Dose Administered', 
                    'Male(Individuals Vaccinated)', 'Female(Individuals Vaccinated)']
    for col in numeric_cols:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors='coerce').fillna(0)

    # Ensure we only have state-level data (if 'India' as a row exists, remove it)
    if 'State' in df.columns:
        df = df[df['State'] != 'India']

    # Sort and take latest data per state if historical
    if 'Updated On' in df.columns and 'State' in df.columns:
        df['Updated On'] = pd.to_datetime(df['Updated On'], errors='coerce')
        df = df.sort_values('Updated On').groupby('State').last().reset_index()

    # ---------------------------------------------------------
    # a. Describe the dataset
    # ---------------------------------------------------------
    print("\n" + "-"*60)
    print("a. DATASET DESCRIPTION")
    print("-"*60)
    print(f"Total Rows: {df.shape[0]}")
    print(f"Total Columns: {df.shape[1]}")
    print("\nColumn Names & Types:")
    print(df.dtypes)
    print("\nStatistical Summary:")
    print(df.describe().map(lambda x: f"{x:,.0f}"))

    # ---------------------------------------------------------
    # b. Number of persons state-wise vaccinated for first dose
    # ---------------------------------------------------------
    print("\n" + "-"*60)
    print("b. FIRST DOSE ADMINISTERED STATE-WISE")
    print("-"*60)
    dose1_statewise = df[['State', 'First Dose Administered']].sort_values(by='First Dose Administered', ascending=False)
    print(dose1_statewise.to_string(index=False))

    # ---------------------------------------------------------
    # c. Number of persons state-wise vaccinated for second dose
    # ---------------------------------------------------------
    print("\n" + "-"*60)
    print("c. SECOND DOSE ADMINISTERED STATE-WISE")
    print("-"*60)
    dose2_statewise = df[['State', 'Second Dose Administered']].sort_values(by='Second Dose Administered', ascending=False)
    print(dose2_statewise.to_string(index=False))

    # ---------------------------------------------------------
    # d. Number of Males vaccinated
    # ---------------------------------------------------------
    total_male = df['Male(Individuals Vaccinated)'].sum()
    print("\n" + "-"*60)
    print("d. TOTAL MALES VACCINATED IN INDIA")
    print("-"*60)
    print(f"Total Males: {total_male:,.0f}")

    # ---------------------------------------------------------
    # e. Number of females vaccinated
    # ---------------------------------------------------------
    total_female = df['Female(Individuals Vaccinated)'].sum()
    print("\n" + "-"*60)
    print("e. TOTAL FEMALES VACCINATED IN INDIA")
    print("-"*60)
    print(f"Total Females: {total_female:,.0f}")

    # Visualization (Optional but good for a project)
    plt.figure(figsize=(12, 6))
    plt.bar(df['State'], df['First Dose Administered'], label='First Dose', color='skyblue')
    plt.bar(df['State'], df['Second Dose Administered'], label='Second Dose', color='salmon')
    plt.xticks(rotation=45)
    plt.title("State-wise Vaccination Progress")
    plt.legend()
    plt.tight_layout()
    plt.savefig("vaccination_summary.png")
    print(f"\n[INFO] Summary chart saved as 'vaccination_summary.png'")

if __name__ == "__main__":
    run_mini_project()
