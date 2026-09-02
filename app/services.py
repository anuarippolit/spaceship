import os
import joblib
import pandas as pd
import numpy as np

MODEL_PATH = os.path.join("models", "spaceship_predict.pkl")

class ModelService:
    def __init__(self, model_path: str = MODEL_PATH):
        try:
            self.model = joblib.load(model_path)
            print(f"Model loaded from {model_path}")
        except Exception as e:
            print(f"Failed to load model: {e}")
            self.model = None

    def feature_engineering(self, df: pd.DataFrame) -> pd.DataFrame:
        df = df.copy()
        spending_cols = ['RoomService', 'FoodCourt', 'ShoppingMall', 'Spa', 'VRDeck']

        for col in spending_cols:
            df.loc[df['CryoSleep'] == True, col] = df.loc[df['CryoSleep'] == True, col].fillna(0.0)

        total_spent = df[spending_cols].fillna(0).sum(axis=1)
        df.loc[total_spent > 0, 'CryoSleep'] = False

        df['TotalSpent'] = total_spent
        df['NoSpent'] = (df['TotalSpent'] == 0).astype(int)

        for col in spending_cols + ['TotalSpent']:
            df[col] = np.log1p(df[col].fillna(0))

        cabin_split = df['Cabin'].astype(str).str.split('/', expand=True)
        df['Cabin_Deck'] = cabin_split[0]
        df['Cabin_Num'] = pd.to_numeric(cabin_split[1], errors='coerce')
        df['Cabin_Side'] = cabin_split[2]

        df['Group_ID'] = df['PassengerId'].astype(str).str.split('_', expand=True)[0]
        df['Group_Size'] = df['Group_ID'].map(df['Group_ID'].value_counts()).fillna(1)

        df['Surname'] = df['Name'].astype(str).str.split(' ', expand=True)[1]
        df['Family_Size'] = df['Surname'].map(df['Surname'].value_counts()).fillna(1)

        cat_cols = ['HomePlanet', 'Destination', 'Cabin_Deck', 'Cabin_Side', 'Surname', 'CryoSleep', 'VIP']
        for col in cat_cols:
            if col in df.columns:
                df[col] = df[col].astype(str).replace({'nan': np.nan, 'None': np.nan, 'True': 'True', 'False': 'False'})

        drop_cols = ['PassengerId', 'Name', 'Cabin', 'Group_ID']
        return df.drop(columns=[c for c in drop_cols if c in df.columns])

    def predict(self, raw_data: dict):
        raw_df = pd.DataFrame([raw_data])
        processed_df = self.feature_engineering(raw_df)
        
        pred = self.model.predict(processed_df)[0]
        prob = self.model.predict_proba(processed_df)[0][1]
        
        return bool(pred), round(float(prob), 4)

model_service = ModelService()