"""
Standalone Multi-Agent System for API Bridge
This version removes Streamlit dependencies and focuses on core functionality
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib
import json
import io
import base64
from typing import Dict, Any, Optional, Tuple, List
import re

# Set matplotlib backend for non-interactive use
matplotlib.use('Agg')

class FileIngestionAgent:
    """Handles file uploads and data ingestion"""
    
    @staticmethod
    def ingest_file(file) -> Optional[pd.DataFrame]:
        """Process uploaded file and return DataFrame"""
        try:
            filename = file.filename.lower()
            
            if filename.endswith('.csv'):
                return pd.read_csv(file)
            elif filename.endswith(('.xlsx', '.xls')):
                return pd.read_excel(file)
            elif filename.endswith('.txt'):
                # Try to read as CSV first, then as plain text
                try:
                    return pd.read_csv(file)
                except:
                    # Read as plain text and create DataFrame
                    content = file.read().decode('utf-8')
                    lines = content.split('\n')
                    return pd.DataFrame({'content': lines})
            else:
                raise ValueError(f"Unsupported file type: {filename}")
                
        except Exception as e:
            print(f"Error ingesting file: {e}")
            return None
    
    @staticmethod
    def get_column_metadata(df: pd.DataFrame) -> Dict[str, str]:
        """Extract metadata about DataFrame columns"""
        metadata = {}
        for col in df.columns:
            dtype = str(df[col].dtype)
            if 'int' in dtype or 'float' in dtype:
                metadata[col] = 'numeric'
            elif 'datetime' in dtype:
                metadata[col] = 'datetime'
            else:
                metadata[col] = 'categorical'
        return metadata

class QueryUnderstandingAgent:
    """Translates natural language queries into structured analysis plans"""
    
    @staticmethod
    def parse_query(user_query: str, column_metadata: Dict[str, str]) -> Dict[str, Any]:
        """Parse user query and create analysis plan"""
        query_lower = user_query.lower()
        
        # Extract numeric columns
        numeric_cols = [col for col, dtype in column_metadata.items() if dtype == 'numeric']
        categorical_cols = [col for col, dtype in column_metadata.items() if dtype == 'categorical']
        
        plan = {
            'operation': 'describe',
            'target_columns': numeric_cols,
            'visualization_type': None,
            'description': f"Analyzing: {user_query}"
        }
        
        # Pattern matching for different query types
        if any(word in query_lower for word in ['mean', 'average', 'avg']):
            plan['operation'] = 'mean'
            plan['target_columns'] = numeric_cols
            plan['visualization_type'] = 'bar'
            
        elif any(word in query_lower for word in ['sum', 'total']):
            plan['operation'] = 'sum'
            plan['target_columns'] = numeric_cols
            plan['visualization_type'] = 'bar'
            
        elif any(word in query_lower for word in ['count', 'frequency']):
            plan['operation'] = 'count'
            plan['target_columns'] = categorical_cols
            plan['visualization_type'] = 'bar'
            
        elif any(word in query_lower for word in ['correlation', 'correlate']):
            plan['operation'] = 'correlation'
            plan['target_columns'] = numeric_cols
            plan['visualization_type'] = 'heatmap'
            
        elif any(word in query_lower for word in ['trend', 'over time', 'time series']):
            plan['operation'] = 'trend'
            plan['target_columns'] = numeric_cols
            plan['visualization_type'] = 'line'
            
        elif any(word in query_lower for word in ['distribution', 'histogram']):
            plan['operation'] = 'distribution'
            plan['target_columns'] = numeric_cols
            plan['visualization_type'] = 'histogram'
            
        elif any(word in query_lower for word in ['pie', 'percentage']):
            plan['operation'] = 'percentage'
            plan['target_columns'] = categorical_cols
            plan['visualization_type'] = 'pie'
        
        return plan

class DataAnalysisAgent:
    """Executes data analysis operations"""
    
    @staticmethod
    def execute_analysis(df: pd.DataFrame, plan: Dict[str, Any]) -> Tuple[Any, str]:
        """Execute analysis based on plan"""
        operation = plan['operation']
        target_columns = plan['target_columns']
        
        if not target_columns:
            return None, "No suitable columns found for analysis"
        
        try:
            if operation == 'describe':
                result = df[target_columns].describe()
                description = f"Statistical summary of {len(target_columns)} numeric columns"
                
            elif operation == 'mean':
                result = df[target_columns].mean()
                description = f"Average values for {len(target_columns)} columns"
                
            elif operation == 'sum':
                result = df[target_columns].sum()
                description = f"Total values for {len(target_columns)} columns"
                
            elif operation == 'count':
                result = df[target_columns[0]].value_counts() if target_columns else pd.Series()
                description = f"Frequency count for {target_columns[0] if target_columns else 'data'}"
                
            elif operation == 'correlation':
                result = df[target_columns].corr()
                description = f"Correlation matrix for {len(target_columns)} numeric columns"
                
            elif operation == 'trend':
                # Simple trend analysis - take first numeric column
                col = target_columns[0] if target_columns else df.select_dtypes(include=[np.number]).columns[0]
                result = df[col].rolling(window=5).mean()
                description = f"Trend analysis for {col} (5-period moving average)"
                
            elif operation == 'distribution':
                col = target_columns[0] if target_columns else df.select_dtypes(include=[np.number]).columns[0]
                result = df[col].value_counts(bins=10)
                description = f"Distribution of {col} values"
                
            elif operation == 'percentage':
                col = target_columns[0] if target_columns else df.columns[0]
                result = df[col].value_counts(normalize=True) * 100
                description = f"Percentage breakdown of {col}"
                
            else:
                result = df[target_columns].describe()
                description = f"General analysis of {len(target_columns)} columns"
            
            return result, description
            
        except Exception as e:
            return None, f"Analysis error: {str(e)}"

class VisualizationAgent:
    """Generates chart data for frontend"""
    
    @staticmethod
    def generate_chart_code(query: str, data: Any, chart_type: str, description: str) -> Dict[str, Any]:
        """Generate chart data structure for frontend"""
        try:
            if chart_type == 'bar':
                if isinstance(data, pd.Series):
                    chart_data = {
                        'type': 'bar',
                        'data': [
                            {
                                'name': 'Values',
                                'data': data.values.tolist()
                            }
                        ],
                        'categories': data.index.tolist(),
                        'title': f'Bar Chart: {description}'
                    }
                else:
                    chart_data = {
                        'type': 'bar',
                        'data': [
                            {
                                'name': 'Values',
                                'data': [float(x) for x in data.values] if hasattr(data, 'values') else []
                            }
                        ],
                        'categories': data.index.tolist() if hasattr(data, 'index') else [],
                        'title': f'Bar Chart: {description}'
                    }
                    
            elif chart_type == 'line':
                if isinstance(data, pd.Series):
                    chart_data = {
                        'type': 'line',
                        'data': [
                            {
                                'name': 'Trend',
                                'data': data.values.tolist()
                            }
                        ],
                        'categories': list(range(len(data))),
                        'title': f'Line Chart: {description}'
                    }
                else:
                    chart_data = {
                        'type': 'line',
                        'data': [
                            {
                                'name': 'Values',
                                'data': [float(x) for x in data.values] if hasattr(data, 'values') else []
                            }
                        ],
                        'categories': list(range(len(data))) if hasattr(data, '__len__') else [],
                        'title': f'Line Chart: {description}'
                    }
                    
            elif chart_type == 'pie':
                if isinstance(data, pd.Series):
                    chart_data = {
                        'type': 'pie',
                        'data': [
                            {
                                'name': 'Distribution',
                                'data': data.values.tolist()
                            }
                        ],
                        'categories': data.index.tolist(),
                        'title': f'Pie Chart: {description}'
                    }
                else:
                    chart_data = {
                        'type': 'pie',
                        'data': [
                            {
                                'name': 'Values',
                                'data': [float(x) for x in data.values] if hasattr(data, 'values') else []
                            }
                        ],
                        'categories': data.index.tolist() if hasattr(data, 'index') else [],
                        'title': f'Pie Chart: {description}'
                    }
                    
            elif chart_type == 'area':
                if isinstance(data, pd.Series):
                    chart_data = {
                        'type': 'area',
                        'data': [
                            {
                                'name': 'Values',
                                'data': data.values.tolist()
                            }
                        ],
                        'categories': list(range(len(data))),
                        'title': f'Area Chart: {description}'
                    }
                else:
                    chart_data = {
                        'type': 'area',
                        'data': [
                            {
                                'name': 'Values',
                                'data': [float(x) for x in data.values] if hasattr(data, 'values') else []
                            }
                        ],
                        'categories': list(range(len(data))) if hasattr(data, '__len__') else [],
                        'title': f'Area Chart: {description}'
                    }
                    
            else:
                # Default to bar chart
                chart_data = {
                    'type': 'bar',
                    'data': [
                        {
                            'name': 'Values',
                            'data': [float(x) for x in data.values] if hasattr(data, 'values') else []
                        }
                    ],
                    'categories': data.index.tolist() if hasattr(data, 'index') else [],
                    'title': f'Chart: {description}'
                }
            
            return chart_data
            
        except Exception as e:
            return {
                'type': 'bar',
                'data': [{'name': 'Error', 'data': []}],
                'categories': [],
                'title': f'Chart Error: {str(e)}'
            }

class ResponseGenerationAgent:
    """Generates formatted responses"""
    
    @staticmethod
    def generate_response(query: str, analysis_result: Any, description: str, chart_data: Dict[str, Any]) -> Tuple[str, Dict[str, Any]]:
        """Generate comprehensive response with analysis and chart"""
        
        # Format the analysis result
        if isinstance(analysis_result, pd.DataFrame):
            result_text = analysis_result.to_string()
        elif isinstance(analysis_result, pd.Series):
            result_text = analysis_result.to_string()
        else:
            result_text = str(analysis_result)
        
        # Create response
        response = f"""
## Analysis Results

**Query:** {query}

**Description:** {description}

**Results:**
```
{result_text}
```

The analysis has been completed successfully. You can view the visualization below.
"""
        
        return response.strip(), chart_data 