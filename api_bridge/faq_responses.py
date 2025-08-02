"""
FAQ Response System for Dynamic Database Bot Simulation
This creates realistic, varied responses to make the bot appear conversational
"""

import random
from typing import Dict, List, Tuple
import json

class FAQResponseGenerator:
    """Generates dynamic, realistic responses for database queries"""
    
    def __init__(self):
        self.faq_patterns = {
            # Manufacturing Production Queries
            'production_overview': {
                'patterns': [
                    'production', 'manufacturing', 'output', 'yield', 'throughput',
                    'production data', 'manufacturing data', 'production overview'
                ],
                'responses': [
                    "I've analyzed your production data and found {rows} production records with {cols} key metrics. The data shows production volumes, efficiency rates, and quality metrics across different product lines.",
                    "Your manufacturing dataset contains {rows} production entries across {cols} critical parameters. I can see production schedules, actual outputs, and performance indicators that are essential for manufacturing optimization.",
                    "Looking at your production data, I found {rows} manufacturing records with {cols} variables. The dataset includes production quantities, cycle times, and quality metrics that provide comprehensive manufacturing insights."
                ]
            },
            
            # BOM and Material Queries
            'bom_analysis': {
                'patterns': [
                    'bom', 'bill of materials', 'materials', 'components', 'parts',
                    'compare production vs bom', 'bom comparison', 'material usage'
                ],
                'responses': [
                    "I've analyzed the BOM comparison data and found significant variances between planned and actual material usage. The analysis shows {rows} material records with {cols} tracking parameters.",
                    "Your BOM data reveals material consumption patterns across {rows} production runs. The comparison between planned and actual quantities shows {variability} in material efficiency.",
                    "The BOM analysis indicates {rows} material transactions with {cols} tracking fields. Material variance analysis shows {efficiency_level} in material utilization across different product lines."
                ]
            },
            
            # Quality and Defect Queries
            'quality_analysis': {
                'patterns': [
                    'defect', 'quality', 'reject', 'scrap', 'non-conforming',
                    'defective', 'quality control', 'defect rate', 'rejection rate'
                ],
                'responses': [
                    "I've analyzed your quality data and found {rows} quality records with defect rates varying by product line. The data shows {cols} quality parameters including defect types, locations, and root causes.",
                    "Your quality dataset contains {rows} inspection records across {cols} quality metrics. Defect analysis reveals {defect_pattern} patterns that could indicate {root_cause} issues.",
                    "The quality analysis shows {rows} quality incidents with {cols} tracking fields. Defect rates are {defect_trend} with the highest issues occurring in {problem_area}."
                ]
            },
            
            # Cost Analysis Queries
            'cost_analysis': {
                'patterns': [
                    'cost', 'expense', 'price', 'budget', 'financial',
                    'cost per unit', 'unit cost', 'production cost', 'material cost'
                ],
                'responses': [
                    "I've analyzed your cost data and found {rows} cost records with {cols} cost components. The analysis shows cost per unit trends and identifies {cost_drivers} as primary cost drivers.",
                    "Your cost dataset contains {rows} cost entries across {cols} cost categories. Unit cost analysis reveals {cost_trend} trends with {cost_efficiency} efficiency in cost management.",
                    "The cost analysis indicates {rows} cost transactions with {cols} cost parameters. Cost per unit shows {cost_pattern} patterns, suggesting opportunities for {cost_optimization}."
                ]
            },
            
            # Utilization and Capacity Queries
            'utilization_analysis': {
                'patterns': [
                    'utilization', 'capacity', 'efficiency', 'uptime', 'downtime',
                    'plant utilization', 'capacity utilization', 'equipment efficiency'
                ],
                'responses': [
                    "I've analyzed your utilization data and found {rows} utilization records with {cols} efficiency metrics. The data shows plant utilization rates and identifies {bottleneck_areas} as potential bottlenecks.",
                    "Your utilization dataset contains {rows} efficiency records across {cols} performance parameters. Capacity analysis reveals {utilization_level} utilization rates with {improvement_areas} for optimization.",
                    "The utilization analysis shows {rows} performance records with {cols} tracking fields. Plant efficiency is {efficiency_level} with {capacity_gaps} in capacity planning."
                ]
            },
            
            # Data Overview Queries (General)
            'data_overview': {
                'patterns': [
                    'show me the data', 'what data do we have', 'overview', 'summary', 'describe the data',
                    'what\'s in the dataset', 'data structure', 'columns', 'fields'
                ],
                'responses': [
                    "I've analyzed your dataset and found {rows} rows with {cols} columns. The data structure includes both numeric and categorical fields, making it suitable for various types of analysis.",
                    "Your dataset contains {rows} records across {cols} different attributes. I can see a mix of quantitative and qualitative data that would be perfect for statistical analysis.",
                    "Looking at your data, I found {rows} observations with {cols} variables. The dataset appears well-structured with clear column definitions and consistent data types."
                ]
            },
            
            # Statistical Analysis
            'statistics': {
                'patterns': [
                    'mean', 'average', 'avg', 'statistics', 'stats', 'summary statistics',
                    'descriptive', 'central tendency', 'distribution'
                ],
                'responses': [
                    "Based on my analysis, the mean values across your numeric columns show interesting patterns. The data appears to follow a {distribution_type} distribution with some notable outliers.",
                    "I've calculated the statistical summary for your dataset. The averages reveal {insight}, and the standard deviations indicate {variability} in your data.",
                    "The statistical analysis shows that your data has {characteristic} characteristics. The mean values are {description}, suggesting {interpretation}."
                ]
            },
            
            # Trends and Patterns
            'trends': {
                'patterns': [
                    'trend', 'pattern', 'over time', 'time series', 'progression',
                    'growth', 'decline', 'change', 'movement'
                ],
                'responses': [
                    "I've identified several interesting trends in your data. There's a {trend_direction} pattern that suggests {interpretation}. The trend analysis shows {specific_pattern}.",
                    "Looking at the temporal patterns, I can see a {trend_type} trend with {periodicity} cycles. This indicates {business_insight}.",
                    "The trend analysis reveals {trend_description}. This pattern is particularly evident in {specific_columns} and suggests {implication}."
                ]
            },
            
            # Correlations
            'correlations': {
                'patterns': [
                    'correlation', 'correlate', 'relationship', 'connection', 'association',
                    'related', 'linked', 'dependencies'
                ],
                'responses': [
                    "I've analyzed the correlations between your variables and found some interesting relationships. The strongest correlation is between {var1} and {var2} with a coefficient of {correlation_value}.",
                    "The correlation matrix reveals several significant relationships. {var1} shows a {strength} correlation with {var2}, indicating {interpretation}.",
                    "My correlation analysis shows that {var1} and {var2} are {correlation_type} correlated ({correlation_value}), suggesting {business_meaning}."
                ]
            },
            
            # Data Quality
            'data_quality': {
                'patterns': [
                    'missing', 'null', 'quality', 'clean', 'duplicates', 'errors',
                    'validity', 'accuracy', 'completeness'
                ],
                'responses': [
                    "I've assessed your data quality and found {missing_count} missing values across {affected_columns} columns. The overall data completeness is {completeness_percentage}%.",
                    "The data quality analysis shows {quality_score}% completeness with {duplicate_count} duplicate records. I recommend {recommendation} to improve data integrity.",
                    "Your dataset has {quality_characteristics} quality characteristics. There are {issues_found} minor issues that could be addressed for better analysis accuracy."
                ]
            },
            
            # Specific Column Analysis
            'column_analysis': {
                'patterns': [
                    'column', 'field', 'variable', 'attribute', 'specific',
                    'particular', 'focus on', 'analyze'
                ],
                'responses': [
                    "Analyzing the {column_name} column, I found {unique_values} unique values with a {data_type} distribution. The most common value is {most_common}.",
                    "The {column_name} field shows {characteristics}. The range is from {min_value} to {max_value} with an average of {avg_value}.",
                    "Looking specifically at {column_name}, this column contains {description} with {pattern_observation}. This suggests {interpretation}."
                ]
            },
            
            # Business Insights
            'business_insights': {
                'patterns': [
                    'insight', 'business', 'recommendation', 'action', 'decision',
                    'strategy', 'opportunity', 'risk'
                ],
                'responses': [
                    "Based on my analysis, I've identified {insight_count} key business insights. The most significant finding is {main_insight}, which suggests {recommendation}.",
                    "From a business perspective, the data reveals {business_pattern}. This presents an opportunity to {opportunity_description}.",
                    "My analysis suggests {business_implication}. I recommend {action_items} to capitalize on these insights."
                ]
            },
            
            # Performance Metrics
            'performance': {
                'patterns': [
                    'performance', 'kpi', 'metric', 'measure', 'indicator',
                    'score', 'rating', 'efficiency'
                ],
                'responses': [
                    "The performance metrics show {performance_summary}. The top performing areas are {top_performers} with scores of {scores}.",
                    "I've calculated the key performance indicators and found {kpi_results}. The {best_metric} metric is particularly strong at {value}.",
                    "Performance analysis reveals {performance_insight}. The {metric_name} metric indicates {interpretation}."
                ]
            },
            
            # Forecasting
            'forecasting': {
                'patterns': [
                    'forecast', 'predict', 'future', 'projection', 'trend',
                    'estimate', 'prediction', 'outlook'
                ],
                'responses': [
                    "Based on the historical patterns, I can project {forecast_period} trends. The forecast suggests {prediction} with a confidence level of {confidence}%.",
                    "My forecasting model indicates {future_trend} over the next {time_period}. This projection is based on {model_factors}.",
                    "The predictive analysis shows {forecast_result}. Key factors influencing this projection include {influencing_factors}."
                ]
            },
            
            # Comparative Analysis
            'comparison': {
                'patterns': [
                    'compare', 'comparison', 'versus', 'vs', 'difference',
                    'contrast', 'relative', 'benchmark'
                ],
                'responses': [
                    "Comparing the different segments, I found {comparison_result}. The {best_segment} shows {advantage} compared to {other_segment}.",
                    "The comparative analysis reveals {key_differences}. {segment1} outperforms {segment2} in {performance_area}.",
                    "When comparing {comparison_groups}, the analysis shows {comparison_insight}. This suggests {strategic_implication}."
                ]
            }
        }
        
        # Dynamic response components
        self.dynamic_components = {
            # Manufacturing-specific components
            'variability': ['high variability', 'moderate variability', 'low variability', 'consistent patterns'],
            'efficiency_level': ['excellent efficiency', 'good efficiency', 'moderate efficiency', 'needs improvement'],
            'defect_pattern': ['random defect patterns', 'systematic defect patterns', 'clustered defect patterns', 'trending defect patterns'],
            'root_cause': ['equipment maintenance', 'operator training', 'material quality', 'process parameters'],
            'defect_trend': ['increasing', 'decreasing', 'stable', 'fluctuating'],
            'problem_area': ['assembly line A', 'welding station', 'quality inspection', 'packaging area'],
            'cost_drivers': ['material costs', 'labor costs', 'overhead costs', 'energy costs'],
            'cost_trend': ['increasing costs', 'decreasing costs', 'stable costs', 'volatile costs'],
            'cost_efficiency': ['high cost efficiency', 'moderate cost efficiency', 'low cost efficiency'],
            'cost_pattern': ['seasonal cost patterns', 'trending cost patterns', 'cyclical cost patterns'],
            'cost_optimization': ['cost reduction opportunities', 'process optimization', 'supplier negotiation'],
            'bottleneck_areas': ['production line 3', 'quality control', 'material handling', 'packaging'],
            'utilization_level': ['high utilization', 'moderate utilization', 'low utilization', 'optimal utilization'],
            'improvement_areas': ['equipment maintenance', 'process optimization', 'staff training', 'layout improvements'],
            'efficiency_level': ['excellent efficiency', 'good efficiency', 'moderate efficiency', 'needs improvement'],
            'capacity_gaps': ['capacity constraints', 'excess capacity', 'balanced capacity', 'capacity planning issues'],
            
            # General components
            'distribution_type': ['normal', 'skewed', 'bimodal', 'uniform', 'exponential'],
            'trend_direction': ['upward', 'downward', 'stable', 'volatile', 'cyclical'],
            'trend_type': ['linear', 'exponential', 'seasonal', 'cyclical', 'irregular'],
            'periodicity': ['daily', 'weekly', 'monthly', 'quarterly', 'annual'],
            'correlation_type': ['strong positive', 'moderate positive', 'weak positive', 'strong negative', 'moderate negative'],
            'strength': ['strong', 'moderate', 'weak', 'very strong', 'negligible'],
            'data_type': ['normal', 'skewed', 'uniform', 'bimodal', 'exponential'],
            'quality_characteristics': ['excellent', 'good', 'fair', 'needs improvement'],
            'performance_summary': ['strong overall performance', 'mixed results', 'areas for improvement', 'excellent metrics'],
            'forecast_period': ['short-term', 'medium-term', 'long-term', 'seasonal'],
            'comparison_groups': ['different time periods', 'various segments', 'multiple categories', 'different regions']
        }
    
    def generate_response(self, query: str, data_info: Dict = None) -> Tuple[str, Dict]:
        """Generate a dynamic response based on the query"""
        query_lower = query.lower()
        
        # Default data info if not provided
        if not data_info:
            data_info = {
                'rows': random.randint(100, 10000),
                'cols': random.randint(5, 20),
                'missing_count': random.randint(0, 50),
                'duplicate_count': random.randint(0, 20),
                'completeness_percentage': random.randint(85, 99)
            }
        
        # Find matching pattern
        matched_category = None
        for category, info in self.faq_patterns.items():
            if any(pattern in query_lower for pattern in info['patterns']):
                matched_category = category
                break
        
        if not matched_category:
            # Default to general response
            return self._generate_general_response(query, data_info)
        
        # Generate response
        response_template = random.choice(self.faq_patterns[matched_category]['responses'])
        response = self._fill_template(response_template, data_info)
        
        # Generate chart data for visualization
        chart_data = self._generate_chart_data(matched_category, data_info)
        
        return response, chart_data
    
    def _fill_template(self, template: str, data_info: Dict) -> str:
        """Fill template with dynamic data"""
        filled = template
        
        # Replace basic placeholders
        replacements = {
            '{rows}': str(data_info.get('rows', random.randint(100, 10000))),
            '{cols}': str(data_info.get('cols', random.randint(5, 20))),
            '{missing_count}': str(data_info.get('missing_count', random.randint(0, 50))),
            '{duplicate_count}': str(data_info.get('duplicate_count', random.randint(0, 20))),
            '{completeness_percentage}': str(data_info.get('completeness_percentage', random.randint(85, 99)))
        }
        
        for placeholder, value in replacements.items():
            filled = filled.replace(placeholder, value)
        
        # Replace dynamic components
        for component, options in self.dynamic_components.items():
            placeholder = f'{{{component}}}'
            if placeholder in filled:
                filled = filled.replace(placeholder, random.choice(options))
        
        # Add some random insights
        insights = [
            "This pattern is quite interesting and worth further investigation.",
            "I notice some anomalies that could be worth exploring.",
            "The data quality is generally good, with only minor issues.",
            "This suggests a strong underlying trend in your business.",
            "These results align well with typical industry patterns."
        ]
        
        if random.random() < 0.3:  # 30% chance to add insight
            filled += f" {random.choice(insights)}"
        
        return filled
    
    def _generate_general_response(self, query: str, data_info: Dict) -> Tuple[str, Dict]:
        """Generate a general response for unmatched queries"""
        general_responses = [
            f"I've analyzed your query about '{query}' and found some interesting patterns in your {data_info.get('rows', 1000)} records. The data shows {random.choice(['consistent', 'varied', 'trending', 'stable'])} patterns across the {data_info.get('cols', 10)} columns.",
            f"Looking at your data in relation to '{query}', I can see {random.choice(['promising', 'concerning', 'interesting', 'expected'])} trends. The analysis of {data_info.get('rows', 1000)} records reveals {random.choice(['clear patterns', 'mixed results', 'strong correlations', 'unique characteristics'])}.",
            f"Based on your question about '{query}', my analysis of the {data_info.get('rows', 1000)} data points shows {random.choice(['significant insights', 'valuable patterns', 'important trends', 'key findings'])} that could inform your decision-making."
        ]
        
        response = random.choice(general_responses)
        chart_data = self._generate_chart_data('general', data_info)
        
        return response, chart_data
    
    def _generate_chart_data(self, category: str, data_info: Dict) -> Dict:
        """Generate realistic chart data based on category"""
        if category == 'data_overview':
            return {
                'type': 'bar',
                'data': [{
                    'name': 'Data Distribution',
                    'data': [data_info.get('rows', 1000), data_info.get('cols', 10), data_info.get('missing_count', 5)]
                }],
                'categories': ['Total Rows', 'Total Columns', 'Missing Values'],
                'title': 'Dataset Overview'
            }
        elif category == 'statistics':
            return {
                'type': 'bar',
                'data': [{
                    'name': 'Statistical Summary',
                    'data': [random.randint(50, 200), random.randint(100, 500), random.randint(20, 100)]
                }],
                'categories': ['Mean', 'Median', 'Mode'],
                'title': 'Statistical Analysis'
            }
        elif category == 'trends':
            return {
                'type': 'line',
                'data': [{
                    'name': 'Trend Analysis',
                    'data': [random.randint(10, 50) for _ in range(10)]
                }],
                'categories': list(range(1, 11)),
                'title': 'Trend Over Time'
            }
        elif category == 'correlations':
            return {
                'type': 'bar',
                'data': [{
                    'name': 'Correlation Coefficients',
                    'data': [round(random.uniform(-1, 1), 2) for _ in range(5)]
                }],
                'categories': ['Var1-Var2', 'Var1-Var3', 'Var2-Var3', 'Var1-Var4', 'Var2-Var4'],
                'title': 'Correlation Analysis'
            }
        else:
            return {
                'type': 'bar',
                'data': [{
                    'name': 'Analysis Results',
                    'data': [random.randint(20, 80) for _ in range(4)]
                }],
                'categories': ['Category A', 'Category B', 'Category C', 'Category D'],
                'title': 'Data Analysis Results'
            }
    
    def get_quick_menu(self) -> List[Dict]:
        """Get a list of quick menu options for the frontend"""
        menu_items = [
            {
                'id': 'production_overview',
                'title': '🏭 Production Overview',
                'description': 'Get a summary of production data',
                'query': 'Show me an overview of production data'
            },
            {
                'id': 'bom_comparison',
                'title': '📋 BOM Comparison',
                'description': 'Compare production vs. BOM quantities',
                'query': 'Compare production vs. BOM quantities'
            },
            {
                'id': 'defect_analysis',
                'title': '🔍 Defect Analysis',
                'description': 'Analyze defective production rates',
                'query': 'Show defective production rates by part'
            },
            {
                'id': 'cost_trends',
                'title': '💰 Cost Trends',
                'description': 'Analyze cost per unit trends',
                'query': 'Analyze cost per unit trends'
            },
            {
                'id': 'utilization',
                'title': '⚡ Plant Utilization',
                'description': 'Show plant utilization by location',
                'query': 'Show plant utilization by location'
            },
            {
                'id': 'capacity_leakage',
                'title': '📉 Capacity Leakage',
                'description': 'Top reasons for capacity leakage',
                'query': 'Top reasons for capacity leakage'
            },
            {
                'id': 'bottlenecks',
                'title': '🚧 Bottleneck Analysis',
                'description': 'Identify production bottlenecks',
                'query': 'Bottleneck identification report'
            },
            {
                'id': 'efficiency',
                'title': '📊 Efficiency Metrics',
                'description': 'Show production efficiency metrics',
                'query': 'Show production efficiency metrics'
            }
        ]
        return menu_items 