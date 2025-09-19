import pandas as pd
import re

class FAQRetriever:
    def __init__(self, csv_path):
        self.df = pd.read_csv(csv_path)
        print(f"Loaded CSV with columns: {self.df.columns.tolist()}")
        print(f"First few rows:\n{self.df.head()}")
        
        # Ensure we have the right columns
        if 'Question' not in self.df.columns or 'Answer' not in self.df.columns:
            raise ValueError(f"CSV must have 'Question' and 'Answer' columns. Found: {self.df.columns.tolist()}")
        
        self.df['Question'] = self.df['Question'].astype(str)
        self.df['Answer'] = self.df['Answer'].astype(str)
        # Reset index to ensure we have clean integer indices
        self.df = self.df.reset_index(drop=True)

    def keyword_search(self, query, top_k=1):
        # Simple keyword-based similarity
        query = query.lower()
        scores = []
        for idx, row in self.df.iterrows():
            question = str(row['Question']).lower()
            score = sum(1 for word in re.findall(r'\w+', query) if word in question)
            scores.append((score, int(idx)))  # Ensure idx is an integer
        scores.sort(reverse=True)
        best_idxs = [idx for score, idx in scores[:top_k] if score > 0]
        return self.df.iloc[best_idxs] if best_idxs else self.df.iloc[[0]]
