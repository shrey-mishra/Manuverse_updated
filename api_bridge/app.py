from flask import Flask, request, jsonify
from flask_cors import CORS
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib
import json
import io
import base64
import tempfile
import os
from typing import Dict, Any, Optional, Tuple

# Import standalone agents (no Streamlit dependencies)
from agents import (
    FileIngestionAgent, 
    QueryUnderstandingAgent, 
    DataAnalysisAgent, 
    VisualizationAgent, 
    ResponseGenerationAgent
)
from faq_responses import FAQResponseGenerator

app = Flask(__name__)
CORS(app)

# Set matplotlib backend
matplotlib.use('Agg')

# Global variable to store current data
current_data = None
current_metadata = None

# Initialize FAQ response generator
faq_generator = FAQResponseGenerator()

@app.route('/api/upload', methods=['POST'])
def upload_file():
    """Handle file uploads"""
    global current_data, current_metadata
    
    if 'file' not in request.files:
        return jsonify({'error': 'No file provided'}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    try:
        # Use FileIngestionAgent to process the file
        df = FileIngestionAgent.ingest_file(file)
        if df is None:
            return jsonify({'error': 'Failed to process file'}), 400
        
        # Store the data globally
        current_data = df
        current_metadata = FileIngestionAgent.get_column_metadata(df)
        
        # Return preview data
        preview_data = {
            'columns': df.columns.tolist(),
            'rows': df.head(3).values.tolist(),
            'total_rows': len(df),
            'total_columns': len(df.columns)
        }
        
        return jsonify({
            'message': 'File uploaded successfully',
            'preview': preview_data
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/analyze', methods=['POST'])
def analyze_data():
    """Handle analysis queries"""
    global current_data, current_metadata
    
    data = request.get_json()
    query = data.get('query', '')
    
    if not query:
        return jsonify({'error': 'No query provided'}), 400
    
    try:
        # If no data is uploaded, use FAQ system for demo responses
        if current_data is None:
            response, chart_data = faq_generator.generate_response(query)
            return jsonify({
                'analysis': response,
                'chart': chart_data
            })
        
        # Use the multi-agent system to process the query
        plan = QueryUnderstandingAgent.parse_query(query, current_metadata)
        analysis_result, description = DataAnalysisAgent.execute_analysis(current_data, plan)
        
        # Generate visualization if applicable
        chart_data = None
        if plan.get('visualization_type'):
            chart_code = VisualizationAgent.generate_chart_code(
                query, analysis_result, plan['visualization_type'], description
            )
            
            # Create a simple chart data structure for the frontend
            if plan['visualization_type'] == 'bar':
                if isinstance(analysis_result, pd.Series):
                    chart_data = {
                        'type': 'bar',
                        'title': f'Analysis: {query}',
                        'data': [{'name': str(k), 'value': float(v)} for k, v in analysis_result.items()]
                    }
                elif isinstance(analysis_result, pd.DataFrame):
                    chart_data = {
                        'type': 'bar',
                        'title': f'Analysis: {query}',
                        'data': [{'name': str(row.iloc[0]), 'value': float(row.iloc[1])} 
                               for _, row in analysis_result.iterrows()]
                    }
            elif plan['visualization_type'] == 'line':
                chart_data = {
                    'type': 'line',
                    'title': f'Analysis: {query}',
                    'data': [{'name': str(k), 'value': float(v)} for k, v in analysis_result.items()]
                }
        
        # Generate response
        response_text, _ = ResponseGenerationAgent.generate_response(
            query, analysis_result, description, chart_code if chart_data else ""
        )
        
        return jsonify({
            'analysis': response_text,
            'chart': chart_data,
            'raw_result': str(analysis_result) if not isinstance(analysis_result, (pd.DataFrame, pd.Series)) else analysis_result.to_dict()
        })
        
    except Exception as e:
        return jsonify({'error': f'Analysis failed: {str(e)}'}), 500

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'data_loaded': current_data is not None,
        'columns': current_metadata.keys() if current_metadata else []
    })

@app.route('/api/sample-data', methods=['POST'])
def generate_sample_data():
    """Generate sample data for testing"""
    global current_data, current_metadata
    
    # Create sample sales data
    np.random.seed(42)
    dates = pd.date_range('2024-01-01', periods=100, freq='D')
    regions = ['North', 'South', 'East', 'West']
    products = ['Product A', 'Product B', 'Product C', 'Product D']
    
    sample_data = {
        'date': np.random.choice(dates, 100),
        'region': np.random.choice(regions, 100),
        'product': np.random.choice(products, 100),
        'sales': np.random.randint(100, 1000, 100),
        'revenue': np.random.uniform(1000, 5000, 100),
        'customers': np.random.randint(10, 50, 100)
    }
    
    current_data = pd.DataFrame(sample_data)
    current_metadata = FileIngestionAgent.get_column_metadata(current_data)
    
    preview_data = {
        'columns': current_data.columns.tolist(),
        'rows': current_data.head(3).values.tolist(),
        'total_rows': len(current_data),
        'total_columns': len(current_data.columns)
    }
    
    return jsonify({
        'message': 'Sample data generated successfully',
        'preview': preview_data
    })

@app.route('/api/quick-menu', methods=['GET'])
def get_quick_menu():
    """Get quick menu options for the frontend"""
    try:
        menu_items = faq_generator.get_quick_menu()
        return jsonify({
            'menu_items': menu_items
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000) 