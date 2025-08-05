import pandas as pd
import json
import pandas as pd

# 1. Load the CSV file
file_path = "products.csv"  
df = pd.read_csv(file_path)

def filter_by_category(df, category_name):
    return df[df['category'].str.lower() == category_name.lower()]

def sort_by_price(df):
    return df.sort_values(by='price USD', ascending=True)
def get_unique_categorey(df:pd.DataFrame):
    return df['category'].unique()
def json_convert(df,file_name:str):
    return df.to_json(file_name, indent=4)

# --- Main Execution ---

if __name__=='__main__':
    unique_categorey=get_unique_categorey(df=df)
    for categorey in unique_categorey:
        filter_categorey=filter_by_category(df=df,category_name=categorey)
        filter_categorey=sort_by_price(df=filter_categorey)
        json_convert(filter_categorey,f"{categorey}_recored")