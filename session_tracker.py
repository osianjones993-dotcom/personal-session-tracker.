import pandas as pd
import os
from datetime import datetime

excel_file_path = "sessions.xlsx"

columns = ["Date", "Session Length", "Energy Before", "Energy After", "Pain", "Dizziness", "Notes"]

def load_or_create_dataframe(path, cols):
    if os.path.exists(path) and os.path.getsize(path) > 0:
        try:
            df = pd.read_excel(path)
            for col in cols:
                if col not in df.columns:
                    df[col] = None
            return df[cols]
        except:
            return pd.DataFrame(columns=cols)
    return pd.DataFrame(columns=cols)

def get_user_input():
    print("\n--- Enter Session Details ---")
    try:
        session_length = int(input("Session Length (minutes): "))
        energy_before = int(input("Energy Level Before (1-10): "))
        energy_after = int(input("Energy Level After (1-10): "))
        pain = int(input("Pain Level (1-10): "))
        dizziness = input("Dizziness (Yes/No): ").strip().capitalize()
        notes = input("Notes: ").strip()
        return {"Date": datetime.now().strftime("%Y-%m-%d"), "Session Length": session_length, "Energy Before": energy_before, "Energy After": energy_after, "Pain": pain, "Dizziness": dizziness, "Notes": notes}
    except:
        print("Invalid input. Please enter numbers for length, energy, and pain.")
        return None

df = load_or_create_dataframe(excel_file_path, columns)
new_session_data = get_user_input()

if new_session_data:
    df = pd.concat([df, pd.DataFrame([new_session_data])], ignore_index=True)
    df.to_excel(excel_file_path, index=False)
    print("\nSuccess! Data saved to sessions.xlsx")
    print(df.tail())
