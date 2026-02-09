import pandas as pd
import numpy as np
from faker import Faker
import random
import os

# Configuration
NUM_PATIENTS = 5000
DATA_DIR = 'data'
SEED = 42

fake = Faker()
random.seed(SEED)
np.random.seed(SEED)

def generate_hospital_data():
    print("🏥 Simulating 1 Year of ER Admissions...")
    
    data = []
    
    for _ in range(NUM_PATIENTS):
        # 1. Random Admission Timestamp (Past Year)
        admission_time = fake.date_time_between(start_date='-1y', end_date='now')
        
        # 2. Extract Features for Power BI
        # We need these specifically so Power BI doesn't have to calculate them
        day_name = admission_time.strftime('%A') 
        hour = admission_time.hour
        is_weekend = day_name in ['Saturday', 'Sunday']
        
        # 3. Simulate "The Weekend Effect"
        # Base wait = 30 mins
        wait_time = np.random.normal(30, 10)
        
        # Rule: Weekends +15 mins (Staff Shortage)
        if is_weekend:
            wait_time += np.random.normal(15, 5)
            
        # Rule: Overnight (10PM-6AM) +10 mins
        if hour >= 22 or hour <= 6:
            wait_time += np.random.normal(10, 5)
            
        # 4. Severity Score (1=Critical, 5=Minor)
        triage_score = np.random.choice([1, 2, 3, 4, 5], p=[0.1, 0.2, 0.4, 0.2, 0.1])

        data.append({
            "Patient_ID": fake.uuid4().split('-')[0],
            "Admission_Date": admission_time,
            "Day_Name": day_name,     # Explicitly for Power BI Slicers
            "Hour": hour,             # Explicitly for Heatmaps
            "Day_Type": "Weekend" if is_weekend else "Weekday",
            "Wait_Time_Minutes": max(0, round(wait_time, 0)),
            "Triage_Score": triage_score
        })
        
    # Save
    os.makedirs(DATA_DIR, exist_ok=True)
    df = pd.DataFrame(data)
    
    save_path = os.path.join(DATA_DIR, 'hospital_admissions.csv')
    df.to_csv(save_path, index=False)
    
    print(f"✅ Generated {len(df)} records.")
    print(f"📁 Data saved to: {save_path}")
    print("🚀 Now open Power BI Desktop and load this CSV!")

if __name__ == "__main__":
    generate_hospital_data()