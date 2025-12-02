# services.py (new file)
import pandas as pd
import numpy as np
import time
from django.core.paginator import Paginator
from typing import List, Dict, Any, Tuple

class CollegeSearchService:
    def __init__(self, df: pd.DataFrame):
        self.df = df
        self.search_columns = [
            "College Rankings", "college_name", "Location", "Accredation", 
            "Course_Offered", "KCET_Cutoff_Rank", "Sl.no", "course_fee", 
            "Placement", "userrating", "college", "Best_Match", "branchss"
        ]
    
    def search_colleges(self, query: str, search_type: str = 'all', 
                       sort_by: str = 'relevance', sort_order: str = 'asc') -> List[Dict[str, Any]]:
        """
        Search colleges based on query and search type
        """
        if self.df.empty or not query:
            return []
        
        start_time = time.time()
        query_lower = query.lower().strip()
        
        try:
            # Apply search based on type
            if search_type == 'college':
                mask = self.df['college_name'].astype(str).str.lower().str.contains(query_lower, na=False)
            elif search_type == 'branch':
                mask = self.df['branchss'].astype(str).str.lower().str.contains(query_lower, na=False)
            elif search_type == 'location':
                mask = self.df['Location'].astype(str).str.lower().str.contains(query_lower, na=False)
            elif search_type == 'course':
                mask = self.df['Course_Offered'].astype(str).str.lower().str.contains(query_lower, na=False)
            else:  # 'all'
                mask = self._create_comprehensive_mask(query_lower)
            
            filtered_df = self.df[mask].copy()
            
            # Apply sorting
            filtered_df = self._apply_sorting(filtered_df, sort_by, sort_order, query_lower)
            
            # Convert to result format
            results = self._format_search_results(filtered_df)
            
            execution_time = time.time() - start_time
            return results, len(results), execution_time
            
        except Exception as e:
            print(f"Search error: {e}")
            return [], 0, 0
    
    def _create_comprehensive_mask(self, query: str) -> pd.Series:
        """Create a comprehensive search mask across multiple columns"""
        masks = []
        
        # Priority 1: College name and branch (exact matches get higher priority)
        college_mask = self.df['college_name'].astype(str).str.lower().str.contains(query, na=False)
        branch_mask = self.df['branchss'].astype(str).str.lower().str.contains(query, na=False)
        
        # Priority 2: Other relevant columns
        other_columns = ['Location', 'Course_Offered', 'Accredation', 'Placement']
        other_mask = pd.Series([False] * len(self.df))
        
        for col in other_columns:
            if col in self.df.columns:
                col_mask = self.df[col].astype(str).str.lower().str.contains(query, na=False)
                other_mask = other_mask | col_mask
        
        # Combine masks with priority
        return college_mask | branch_mask | other_mask
    
    def _apply_sorting(self, df: pd.DataFrame, sort_by: str, sort_order: str, query: str) -> pd.DataFrame:
        """Apply sorting to search results"""
        ascending = sort_order == 'asc'
        
        if sort_by == 'relevance':
            # Custom relevance scoring
            df['_relevance_score'] = df.apply(
                lambda row: self._calculate_relevance(row, query), 
                axis=1
            )
            df = df.sort_values('_relevance_score', ascending=False)
        elif sort_by == 'name':
            df = df.sort_values('college_name', ascending=ascending)
        elif sort_by == 'fee':
            df['_fee_numeric'] = pd.to_numeric(
                df['course_fee'].replace('--', np.nan), 
                errors='coerce'
            )
            df = df.sort_values('_fee_numeric', ascending=ascending, na_position='last')
        elif sort_by == 'rating':
            df['_rating_numeric'] = pd.to_numeric(
                df['userrating'].replace('--', np.nan), 
                errors='coerce'
            )
            df = df.sort_values('_rating_numeric', ascending=ascending, na_position='last')
        elif sort_by == 'cutoff':
            df['_cutoff_numeric'] = pd.to_numeric(
                df['KCET_Cutoff_Rank'].replace('N/A', np.nan), 
                errors='coerce'
            )
            df = df.sort_values('_cutoff_numeric', ascending=ascending, na_position='last')
        
        return df
    
    def _calculate_relevance(self, row: pd.Series, query: str) -> float:
        """Calculate relevance score for search results"""
        score = 0.0
        query_lower = query.lower()
        
        # College name matches (highest weight)
        college_name = str(row.get('college_name', '')).lower()
        if query_lower in college_name:
            if college_name.startswith(query_lower):
                score += 10  # Exact start match
            else:
                score += 5   # Contains match
        
        # Branch matches (high weight)
        branch = str(row.get('branchss', '')).lower()
        if query_lower in branch:
            score += 4
        
        # Location matches (medium weight)
        location = str(row.get('Location', '')).lower()
        if query_lower in location:
            score += 3
        
        # Other field matches (lower weight)
        other_fields = ['Course_Offered', 'Accredation', 'Placement']
        for field in other_fields:
            field_value = str(row.get(field, '')).lower()
            if query_lower in field_value:
                score += 1
        
        return score
    
    def _format_search_results(self, df: pd.DataFrame) -> List[Dict[str, Any]]:
        """Format DataFrame rows into search result dictionaries"""
        results = []
        
        for _, row in df.iterrows():
            result = {
                "id": str(row.get("Sl.no", "")),
                "college": str(row.get("college_name", "Unknown")),
                "location": str(row.get("Location", "N/A")).split('\n')[0],
                "branches": str(row.get("branchss", "")).replace('\n', ', '),
                "fee": str(row.get("course_fee", "--")),
                "placement": str(row.get("Placement", "--")),
                "rating": str(row.get("userrating", "--")),
                "accreditation": str(row.get("Accredation", "Not specified")),
                "cutoff": str(row.get("KCET_Cutoff_Rank", "N/A")),
                "college_code": str(row.get("College_code", "")),
            }
            results.append(result)
        
        return results
    
    def get_search_suggestions(self, query: str, limit: int = 10) -> List[str]:
        """Get search suggestions for autocomplete"""
        if self.df.empty or not query:
            return []
        
        query_lower = query.lower().strip()
        suggestions = set()
        
        try:
            # Search in college names
            college_matches = self.df[
                self.df['college_name'].astype(str).str.lower().str.contains(query_lower, na=False)
            ]['college_name'].unique()
            
            for match in college_matches[:5]:  # Limit college suggestions
                suggestions.add(str(match))
            
            # Search in branches
            branch_matches = self.df[
                self.df['branchss'].astype(str).str.lower().str.contains(query_lower, na=False)
            ]['branchss'].unique()
            
            for match in branch_matches[:3]:  # Limit branch suggestions
                branches = str(match).split('\n')
                for branch in branches:
                    if query_lower in branch.lower():
                        suggestions.add(branch.strip())
            
            # Search in locations
            location_matches = self.df[
                self.df['Location'].astype(str).str.lower().str.contains(query_lower, na=False)
            ]['Location'].unique()
            
            for match in location_matches[:2]:  # Limit location suggestions
                suggestions.add(str(match))
            
            return list(suggestions)[:limit]
            
        except Exception as e:
            print(f"Suggestion error: {e}")
            return []