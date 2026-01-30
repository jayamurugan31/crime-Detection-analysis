import pandas as pd
import random

crime_types = ["Theft", "Murder", "Robbery", "Assault"]
locations = ["College Gate","Hostel Road","Bus Stand","Library","Market","Park"]
area_types = ["College","Public","Street"]
days = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
times = ["Morning","Afternoon","Evening","Night"]
weapons = ["None","Knife"]
repeat = ["Yes","No"]
ages = ["Teen","Adult"]
risks = ["Low","Medium","High"]

rows = []

for i in range(1,501):   # 500 records
    row = [
        i,
        random.choice(crime_types),
        random.choice(locations),
        random.choice(area_types),
        random.choice(days),
        random.choice(times),
        random.choice(weapons),
        random.choice(repeat),
        random.choice(ages),
        random.choice(risks)
    ]
    rows.append(row)

columns = ["Crime_ID","Crime_Type","Location","Area_Type",
           "Day","Time","Weapon_Used","Repeated_Area",
           "Suspect_Age_Group","Risk_Level"]

df = pd.DataFrame(rows, columns=columns)
df.to_csv("crime_dataset.csv", index=False)

print("Synthetic dataset generated successfully!")
