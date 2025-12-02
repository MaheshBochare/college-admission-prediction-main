# utils.py
import pandas as pd
import numpy as np
import re
import os

def extract_college_names(series):
    """Extract college names from the series"""
    college_name = None
    college_names = []
    for value in series:
        if pd.notna(value) and isinstance(value, str) and re.match(r'[A-Z]\d{3}', value):
            college_name = value
        college_names.append(college_name)
    return college_names

def clean_college_name(name):
    """Clean college name by removing codes and newlines"""
    if pd.isna(name):
        return ""
    cleaned = re.sub(r'\bE\d{3}\b|\n', '', str(name)).strip()
    return cleaned

def rename_columns_in_df(df, round_type, year):
    """Rename columns with round type and year suffix"""
    categories = ["1G", "1K", "1R", "2AG", "2AK", "2AR", "2BG", "2BK", "2BR", 
                  "3AG", "3AK", "3AR", "3BG", "3BK", "3BR", "GM", "GMK", "GMR", 
                  "SCG", "SCK", "SCR", "STG", "STK", "STR"]
    
    column_mapping = {}
    for col in df.columns:
        if col in categories:
            column_mapping[col] = f"{col}_{round_type}{year}"
    
    return df.rename(columns=column_mapping)

def categorize_branch(branch):
    """Categorize branch into predefined streams"""
    if pd.isna(branch):
        return 'Other'
        
    branch_str = str(branch).strip()
    
    # Your category mapping here (same as before)
    categories = {
        'Computer Science & Engineering (CS)': [
            'B Tech in CG', 'CS', 'CSC', 'Computer Engineering', 
            # ... include all your categories
        ],
        # ... other categories
        'others': ['EB EAT', 'BK B Tech in EN', 'CN B Tech in IB', 'DD B Tech in MS']
    }
    
    for category, keywords in categories.items():
        if any(keyword in branch_str for keyword in keywords):
            return category
    return 'Other'

def preprocess_data(filepath, round_type, year):
    """Preprocess the Excel data for cutoff analysis"""
    try:
        # Load all sheets from Excel
        sheets_dict = pd.read_excel(filepath, sheet_name=None)
        if not sheets_dict:
            raise ValueError("No sheets found in the Excel file")
            
        all_sheets_df = pd.concat(sheets_dict.values(), ignore_index=True)

        # Extract college names from first column
        all_sheets_df['college name'] = extract_college_names(all_sheets_df.iloc[:, 0])

        # Filter rows
        all_sheets_df = all_sheets_df[
            ~all_sheets_df['Unnamed: 0'].astype(str).str.match(r'[A-Z]\d{3}', na=False) &
            all_sheets_df['Unnamed: 0'].notna()
        ].copy()

        # Add college and branch codes
        all_sheets_df["College Code"] = all_sheets_df["college name"].astype(str).str[:4]
        all_sheets_df["Branchcc"] = all_sheets_df["Unnamed: 0"].str.split().str[0]
        all_sheets_df['code_branch'] = all_sheets_df.apply(
            lambda row: str(row['College Code']) + ' ' + str(row['Branchcc']), axis=1
        )

        # Clean college names
        all_sheets_df['college name'] = all_sheets_df['college name'].apply(clean_college_name)

        # Assign proper column names
        expected_columns = ["Branch", '1G', "1K", "1R", "2AG", "2AK", "2AR", "2BG", "2BK", "2BR", 
                           "3AG", "3AK", "3AR", "3BG", "3BK", "3BR", "GM", "GMK", "GMR", "SCG", 
                           "SCK", "SCR", "STG", "STK", "STR", 'collegename', 'College Code', 'Brabchcc', 'code_branch']
        
        # Handle column count mismatch
        if len(all_sheets_df.columns) > len(expected_columns):
            all_sheets_df = all_sheets_df.iloc[:, :len(expected_columns)]
        elif len(all_sheets_df.columns) < len(expected_columns):
            for i in range(len(all_sheets_df.columns), len(expected_columns)):
                all_sheets_df[f'extra_col_{i}'] = None
        
        all_sheets_df.columns = expected_columns[:len(all_sheets_df.columns)]

        # Categorize branches into streams
        all_sheets_df['Stream'] = all_sheets_df['Branch'].apply(categorize_branch)

        # Try to merge with static college data if available
        try:
            static_data_path = r"C:\Users\mahes\OneDrive\Desktop\kcet\New folder\kcet_portal\portal\cutoffanalysis(final).xlsx"
            if os.path.exists(static_data_path):
                df2 = pd.read_excel(static_data_path)
                if 'College_code' in df2.columns and 'Location' in df2.columns and 'College Type_2gen24' in df2.columns:
                    df2 = df2[['College_code', 'Location', 'College Type_2gen24']]
                    df2.rename(columns={'College_code': 'College Code', 'College Type_2gen24': 'College Type'}, inplace=True)
                    df2 = df2.drop_duplicates()
                    all_sheets_df = pd.merge(all_sheets_df, df2, on="College Code", how="left")
        except Exception as e:
            print(f"Warning: Could not merge with static data: {e}")

        # Rename columns with round and year
        all_sheets_df = rename_columns_in_df(all_sheets_df, round_type, year)

        return all_sheets_df
        
    except Exception as e:
        raise Exception(f"Error in preprocess_data: {str(e)}")

def process_and_merge_datasets(file, round_type, year, reset=False, melt_result=True):
    """Process and merge datasets with options for reset and melting"""
    try:
        merged_file = "merged_data.csv"

        # Initialize or load merged dataframe
        if reset or not os.path.exists(merged_file):
            merged_df = pd.DataFrame()
        else:
            merged_df = pd.read_csv(merged_file)

        # Preprocess new data
        new_df = preprocess_data(file, round_type, year)

        # Check for duplicate year data
        cutoff_col = f"cutoff_{year}"
        if cutoff_col in merged_df.columns:
            print(f"Data for year {year} already exists. Skipping duplicate.")
            return merged_df

        # Merge with existing data
        if merged_df.empty:
            merged_df = new_df
        else:
            merged_df = merged_df.merge(
                new_df, 
                on="code_branch", 
                how="outer", 
                suffixes=("", "_dup")
            )
            # Remove duplicate columns
            merged_df = merged_df.loc[:, ~merged_df.columns.str.endswith("_dup")]

        # Clean data
        merged_df = merged_df.dropna(subset=['Brabchcc'])
        merged_df = merged_df.drop_duplicates(subset="code_branch")
        
        final_df = merged_df.copy()
        
        # Save wide format
        merged_df.to_csv(merged_file, index=False)

        # Convert to long format if requested (default to True for CollegeCutoff model)
        if melt_result:
            metadata_cols = ['collegename', 'College Code', 'Brabchcc', 'code_branch', 'Stream']
            optional_cols = ['Location', 'College Type', 'Branch']
            metadata_cols.extend([col for col in optional_cols if col in final_df.columns])
            
            cutoff_cols = [col for col in final_df.columns if re.match(r"^([A-Z0-9]+)_([0-9])([0-9]{2})$", col)]
            
            if cutoff_cols:
                final_df = final_df.melt(
                    id_vars=metadata_cols,
                    value_vars=cutoff_cols,
                    var_name='category_round_year',
                    value_name='cutoff'
                )

                # Extract category, round, year from column names
                pattern_match = final_df['category_round_year'].str.extract(r"^([A-Z0-9]+)_([0-9])([0-9]{2})$")
                if not pattern_match.empty:
                    final_df[['category', 'round', 'year']] = pattern_match
                    final_df['year'] = final_df['year'].astype(int) + 2000
                
                merged_df = final_df

        return merged_df
        
    except Exception as e:
        raise Exception(f"Error in process_and_merge_datasets: {str(e)}")