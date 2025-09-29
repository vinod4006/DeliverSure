"""
DeliverSure with AI-Enhanced Insight Generator
==============================================

This enhanced version integrates Large Language Models (LLMs) to generate
more sophisticated, context-aware insights and recommendations.
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from collections import defaultdict, Counter
import json
import os

# For .env file support
try:
    from dotenv import load_dotenv
    load_dotenv()  # Load environment variables from .env file
    DOTENV_AVAILABLE = True
except ImportError:
    DOTENV_AVAILABLE = False

# For AI integration - these would be installed separately
try:
    import openai
    OPENAI_AVAILABLE = True
except ImportError:
    OPENAI_AVAILABLE = False

try:
    from anthropic import Anthropic
    ANTHROPIC_AVAILABLE = True
except ImportError:
    ANTHROPIC_AVAILABLE = False

class AIEnhancedDeliveryAnalyzer:
    def __init__(self, data_path="data", ai_provider="openai", api_key=None):
        """Initialize the analyzer with AI capabilities"""
        self.data_path = data_path
        self.ai_provider = ai_provider
        
        # Get API key from parameter, .env file, or environment variable
        if api_key:
            self.api_key = api_key
        else:
            # Try to get from environment variables (loaded from .env if available)
            if ai_provider == "openai":
                self.api_key = os.getenv('OPENAI_API_KEY')
            elif ai_provider == "anthropic":
                self.api_key = os.getenv('ANTHROPIC_API_KEY')
            else:
                # Fallback - try both
                self.api_key = os.getenv('OPENAI_API_KEY') or os.getenv('ANTHROPIC_API_KEY')
        
        # Initialize AI client
        self.ai_client = None
        self.setup_ai_client()
        
        # Load data
        self.load_data()
        self.preprocess_data()
    
    def setup_ai_client(self):
        """Setup AI client based on provider"""
        if self.ai_provider == "openai" and OPENAI_AVAILABLE and self.api_key:
            # Initialize OpenAI client with new v1.x syntax
            import openai
            self.ai_client = openai.OpenAI(api_key=self.api_key)
            print("✓ OpenAI client initialized")
        elif self.ai_provider == "anthropic" and ANTHROPIC_AVAILABLE and self.api_key:
            self.ai_client = Anthropic(api_key=self.api_key)
            print("✓ Anthropic client initialized")
        else:
            print("⚠️ AI client not available - falling back to rule-based insights")
    
    def load_data(self):
        """Load all CSV data files"""
        try:
            print("Loading data files...")
            self.orders = pd.read_csv(f"{self.data_path}/orders.csv")
            self.fleet_logs = pd.read_csv(f"{self.data_path}/fleet_logs.csv")
            self.warehouse_logs = pd.read_csv(f"{self.data_path}/warehouse_logs.csv")
            self.external_factors = pd.read_csv(f"{self.data_path}/external_factors.csv")
            self.feedback = pd.read_csv(f"{self.data_path}/feedback.csv")
            self.clients = pd.read_csv(f"{self.data_path}/clients.csv")
            self.warehouses = pd.read_csv(f"{self.data_path}/warehouses.csv")
            self.drivers = pd.read_csv(f"{self.data_path}/drivers.csv")
            print("✓ All data files loaded successfully")
        except Exception as e:
            print(f"Error loading data: {e}")
            raise
    
    def preprocess_data(self):
        """Preprocess and clean the data"""
        date_columns = {
            'orders': ['order_date', 'promised_delivery_date', 'actual_delivery_date', 'created_at'],
            'fleet_logs': ['departure_time', 'arrival_time', 'created_at'],
            'warehouse_logs': ['picking_start', 'picking_end', 'dispatch_time'],
            'external_factors': ['recorded_at'],
            'feedback': ['created_at']
        }
        
        for table, columns in date_columns.items():
            df = getattr(self, table)
            for col in columns:
                if col in df.columns:
                    df[col] = pd.to_datetime(df[col], errors='coerce')
        
        print("✓ Data preprocessing completed")
    
    def correlate_failure_causes(self, order_ids):
        """Correlate failure causes across different data sources"""
        correlations = []
        
        for order_id in order_ids:
            correlation = {'order_id': order_id}
            
            # Get order details
            order = self.orders[self.orders['order_id'] == order_id].iloc[0] if len(self.orders[self.orders['order_id'] == order_id]) > 0 else None
            if order is not None:
                correlation.update({
                    'order_status': order['status'],
                    'failure_reason': order['failure_reason'],
                    'city': order['city'],
                    'order_date': order['order_date'],
                    'client_id': order['client_id'],
                    'amount': order['amount'],
                    'payment_mode': order['payment_mode']
                })
            
            # Get fleet log details
            fleet_log = self.fleet_logs[self.fleet_logs['order_id'] == order_id]
            if not fleet_log.empty:
                correlation.update({
                    'gps_delay_notes': fleet_log.iloc[0]['gps_delay_notes'],
                    'route_code': fleet_log.iloc[0]['route_code'],
                    'driver_id': fleet_log.iloc[0]['driver_id']
                })
            
            # Get warehouse log details
            warehouse_log = self.warehouse_logs[self.warehouse_logs['order_id'] == order_id]
            if not warehouse_log.empty:
                correlation.update({
                    'warehouse_notes': warehouse_log.iloc[0]['notes'],
                    'warehouse_id': warehouse_log.iloc[0]['warehouse_id']
                })
            
            # Get external factors
            external = self.external_factors[self.external_factors['order_id'] == order_id]
            if not external.empty:
                correlation.update({
                    'traffic_condition': external.iloc[0]['traffic_condition'],
                    'weather_condition': external.iloc[0]['weather_condition'],
                    'event_type': external.iloc[0]['event_type']
                })
            
            # Get customer feedback
            feedback = self.feedback[self.feedback['order_id'] == order_id]
            if not feedback.empty:
                correlation.update({
                    'customer_feedback': feedback.iloc[0]['feedback_text'],
                    'sentiment': feedback.iloc[0]['sentiment'],
                    'rating': feedback.iloc[0]['rating']
                })
            
            correlations.append(correlation)
        
        return correlations
    
    def generate_ai_insights(self, analysis_data, use_case_context):
        """Generate AI-powered insights using LLMs"""
        if not self.ai_client:
            return self.generate_rule_based_insights(analysis_data, use_case_context)
        
        try:
            # Prepare structured data for AI analysis
            prompt = self.create_analysis_prompt(analysis_data, use_case_context)
            
            if self.ai_provider == "openai":
                response = self.ai_client.chat.completions.create(
                    model="gpt-4",
                    messages=[
                        {"role": "system", "content": "You are an expert logistics analyst specializing in delivery operations and failure analysis."},
                        {"role": "user", "content": prompt}
                    ],
                    max_tokens=1000,
                    temperature=0.7
                )
                return response.choices[0].message.content
            
            elif self.ai_provider == "anthropic":
                response = self.ai_client.messages.create(
                    model="claude-3-sonnet-20240229",
                    max_tokens=1000,
                    messages=[{"role": "user", "content": prompt}]
                )
                return response.content[0].text
        
        except Exception as e:
            print(f"AI analysis failed: {e}, falling back to rule-based insights")
            return self.generate_rule_based_insights(analysis_data, use_case_context)
    
    def create_analysis_prompt(self, analysis_data, use_case_context):
        """Create a structured prompt for AI analysis"""
        prompt = f"""
As a logistics operations expert, analyze the following delivery failure data and provide insights:

CONTEXT: {use_case_context}

DATA SUMMARY:
- Total Orders: {analysis_data.get('total_orders', 0)}
- Failed Orders: {analysis_data.get('failed_orders', 0)}
- Failure Rate: {analysis_data.get('failure_rate', 0):.1f}%

FAILURE PATTERNS:
{json.dumps(analysis_data.get('failure_patterns', {}), indent=2)}

EXTERNAL FACTORS:
{json.dumps(analysis_data.get('external_factors', {}), indent=2)}

OPERATIONAL ISSUES:
{json.dumps(analysis_data.get('operational_issues', {}), indent=2)}

CUSTOMER FEEDBACK THEMES:
{json.dumps(analysis_data.get('feedback_themes', {}), indent=2)}

Please provide:
1. ROOT CAUSE ANALYSIS: Identify the top 3 root causes with their interconnections
2. BUSINESS IMPACT: Quantify the impact on operations, costs, and customer satisfaction
3. STRATEGIC RECOMMENDATIONS: Provide 5 specific, actionable recommendations prioritized by impact and feasibility
4. PREDICTIVE INSIGHTS: Identify potential future risks and early warning indicators
5. SUCCESS METRICS: Suggest KPIs to measure improvement

Format your response in a clear, executive-friendly manner with bullet points and specific numbers where applicable.
"""
        return prompt
    
    def generate_rule_based_insights(self, analysis_data, use_case_context):
        """Fallback rule-based insight generation"""
        insights = []
        
        failure_rate = analysis_data.get('failure_rate', 0)
        
        if failure_rate > 50:
            insights.append("🚨 CRITICAL: Failure rate exceeds 50% - immediate intervention required")
        elif failure_rate > 30:
            insights.append("⚠️ HIGH: Failure rate above acceptable threshold - systematic review needed")
        elif failure_rate > 15:
            insights.append("📊 MODERATE: Failure rate requires attention and optimization")
        else:
            insights.append("✅ GOOD: Failure rate within acceptable range")
        
        # Add specific recommendations based on patterns
        patterns = analysis_data.get('failure_patterns', {})
        if 'Address not found' in str(patterns):
            insights.append("💡 RECOMMENDATION: Implement address verification system")
        if 'Stock' in str(patterns):
            insights.append("💡 RECOMMENDATION: Improve inventory management")
        if 'Weather' in str(analysis_data.get('external_factors', {})):
            insights.append("💡 RECOMMENDATION: Develop weather contingency plans")
        
        return "\n".join(insights)
    
    def ai_enhanced_city_analysis(self, city, date):
        """AI-enhanced city delay analysis"""
        print(f"\n=== AI-ENHANCED ANALYSIS: {city} on {date} ===")
        
        # Get basic data
        city_orders = self.orders[
            (self.orders['city'].str.contains(city, case=False, na=False)) &
            (self.orders['order_date'].dt.date == pd.to_datetime(date).date())
        ]
        
        failed_orders = city_orders[city_orders['status'].isin(['Failed', 'Returned'])]
        
        # Correlate failure causes
        correlations = self.correlate_failure_causes(failed_orders['order_id'].tolist()[:10])
        
        # Prepare analysis data for AI
        analysis_data = {
            'total_orders': len(city_orders),
            'failed_orders': len(failed_orders),
            'failure_rate': (len(failed_orders)/len(city_orders)*100) if len(city_orders) > 0 else 0,
            'failure_patterns': dict(Counter([c.get('failure_reason') for c in correlations if c.get('failure_reason')])),
            'external_factors': dict(Counter([f"{c.get('weather_condition', '')} weather, {c.get('traffic_condition', '')} traffic" 
                                            for c in correlations if c.get('weather_condition') or c.get('traffic_condition')])),
            'operational_issues': dict(Counter([c.get('warehouse_notes') for c in correlations if c.get('warehouse_notes')])),
            'feedback_themes': dict(Counter([c.get('customer_feedback', '')[:50] for c in correlations if c.get('customer_feedback')]))
        }
        
        use_case_context = f"City-specific delivery analysis for {city} on {date}. Focus on identifying location-specific challenges and infrastructure-related issues."
        
        print("🤖 GENERATING AI-POWERED INSIGHTS...")
        ai_insights = self.generate_ai_insights(analysis_data, use_case_context)
        print("\n" + ai_insights)
        
        return analysis_data
    
    def ai_enhanced_warehouse_analysis(self, warehouse_id, month):
        """AI-enhanced warehouse failure analysis"""
        print(f"\n=== AI-ENHANCED WAREHOUSE ANALYSIS: Warehouse {warehouse_id} - {month} ===")
        
        # Get warehouse info
        warehouse_info = self.warehouses[self.warehouses['warehouse_id'] == warehouse_id]
        warehouse_name = warehouse_info.iloc[0]['warehouse_name'] if not warehouse_info.empty else f"Warehouse {warehouse_id}"
        
        # Get warehouse orders for the month
        month_start = pd.to_datetime(f"2025-{month}-01")
        month_end = pd.to_datetime(f"2025-{month}-31")
        
        warehouse_orders = self.warehouse_logs[
            (self.warehouse_logs['warehouse_id'] == warehouse_id) &
            (self.warehouse_logs['dispatch_time'] >= month_start) &
            (self.warehouse_logs['dispatch_time'] <= month_end)
        ]['order_id'].tolist()
        
        failed_orders = self.orders[
            (self.orders['order_id'].isin(warehouse_orders)) &
            (self.orders['status'].isin(['Failed', 'Returned']))
        ]
        
        # Correlate failure causes
        correlations = self.correlate_failure_causes(failed_orders['order_id'].tolist())
        
        # Prepare analysis data for AI
        analysis_data = {
            'warehouse_name': warehouse_name,
            'total_orders': len(warehouse_orders),
            'failed_orders': len(failed_orders),
            'failure_rate': (len(failed_orders)/len(warehouse_orders)*100) if len(warehouse_orders) > 0 else 0,
            'failure_patterns': dict(Counter([c.get('failure_reason') for c in correlations if c.get('failure_reason')])),
            'warehouse_operations': dict(Counter([c.get('warehouse_notes') for c in correlations if c.get('warehouse_notes')])),
            'transportation_issues': dict(Counter([c.get('gps_delay_notes') for c in correlations if c.get('gps_delay_notes')])),
            'external_factors': dict(Counter([f"{c.get('weather_condition', '')} weather" for c in correlations if c.get('weather_condition')])),
            'customer_satisfaction': {
                'avg_rating': np.mean([c.get('rating', 0) for c in correlations if c.get('rating')]) if correlations else 0,
                'negative_feedback_count': len([c for c in correlations if c.get('sentiment') == 'Negative'])
            }
        }
        
        use_case_context = f"Warehouse operational analysis for {warehouse_name} in month {month}. Focus on operational efficiency, process bottlenecks, and capacity optimization opportunities."
        
        print("🤖 GENERATING AI-POWERED WAREHOUSE INSIGHTS...")
        ai_insights = self.generate_ai_insights(analysis_data, use_case_context)
        print("\n" + ai_insights)
        
        return analysis_data
    
    def ai_enhanced_capacity_planning(self, additional_orders):
        """AI-enhanced capacity planning analysis"""
        print(f"\n=== AI-ENHANCED CAPACITY PLANNING: +{additional_orders:,} Orders ===")
        
        # Current baseline analysis
        current_monthly_orders = len(self.orders[self.orders['order_date'] >= '2025-08-01'])
        current_failures = len(self.orders[
            (self.orders['order_date'] >= '2025-08-01') & 
            (self.orders['status'].isin(['Failed', 'Returned']))
        ])
        
        # Analyze capacity stress indicators
        warehouse_capacity_issues = self.warehouse_logs[
            self.warehouse_logs['notes'].str.contains('delay|slow|issue', case=False, na=False)
        ]
        
        # Prepare analysis data for AI
        analysis_data = {
            'current_monthly_orders': current_monthly_orders,
            'additional_orders': additional_orders,
            'capacity_increase_percentage': (additional_orders / current_monthly_orders * 100) if current_monthly_orders > 0 else 0,
            'current_failure_rate': (current_failures / current_monthly_orders * 100) if current_monthly_orders > 0 else 0,
            'capacity_stress_indicators': len(warehouse_capacity_issues),
            'warehouse_capacity_utilization': self.calculate_warehouse_utilization(),
            'peak_order_days': self.identify_peak_order_patterns(),
            'failure_correlation_with_volume': self.analyze_volume_failure_correlation()
        }
        
        use_case_context = f"Capacity planning for onboarding a new client with {additional_orders:,} additional monthly orders. Focus on infrastructure scaling, risk mitigation, and operational readiness."
        
        print("🤖 GENERATING AI-POWERED CAPACITY INSIGHTS...")
        ai_insights = self.generate_ai_insights(analysis_data, use_case_context)
        print("\n" + ai_insights)
        
        return analysis_data
    
    def calculate_warehouse_utilization(self):
        """Calculate current warehouse capacity utilization"""
        # Simplified utilization calculation based on processing times
        avg_processing_time = self.warehouse_logs['dispatch_time'] - self.warehouse_logs['picking_start']
        return {
            'avg_processing_hours': avg_processing_time.dt.total_seconds().mean() / 3600 if not avg_processing_time.empty else 0,
            'warehouses_count': len(self.warehouses),
            'total_capacity': self.warehouses['capacity'].sum() if 'capacity' in self.warehouses.columns else 0
        }
    
    def identify_peak_order_patterns(self):
        """Identify peak order patterns for capacity planning"""
        if self.orders['order_date'].empty:
            return {}
        
        daily_orders = self.orders.groupby(self.orders['order_date'].dt.date).size()
        return {
            'peak_day_orders': daily_orders.max(),
            'avg_daily_orders': daily_orders.mean(),
            'peak_to_avg_ratio': daily_orders.max() / daily_orders.mean() if daily_orders.mean() > 0 else 0
        }
    
    def analyze_volume_failure_correlation(self):
        """Analyze correlation between order volume and failure rates"""
        daily_stats = self.orders.groupby(self.orders['order_date'].dt.date).agg({
            'order_id': 'count',
            'status': lambda x: (x.isin(['Failed', 'Returned'])).sum()
        }).rename(columns={'order_id': 'total_orders', 'status': 'failed_orders'})
        
        if len(daily_stats) > 1:
            correlation = daily_stats['total_orders'].corr(daily_stats['failed_orders'])
            return {
                'volume_failure_correlation': correlation,
                'high_volume_days_failure_rate': daily_stats[daily_stats['total_orders'] > daily_stats['total_orders'].quantile(0.8)]['failed_orders'].mean()
            }
        return {'volume_failure_correlation': 0, 'high_volume_days_failure_rate': 0}
    
    def demo_ai_capabilities(self):
        """Demonstrate AI-enhanced analysis capabilities"""
        print("🤖 DELIVERSURE WITH AI-ENHANCED INSIGHTS")
        print("=" * 80)
        
        if not self.ai_client:
            print("⚠️ Running in DEMO MODE without AI API keys")
            print("   To enable full AI capabilities, provide API keys for OpenAI or Anthropic")
            print("=" * 80)
        
        # Demo the AI-enhanced analyses
        self.ai_enhanced_city_analysis("Mumbai", "2025-04-23")
        self.ai_enhanced_warehouse_analysis(9, "08")
        self.ai_enhanced_capacity_planning(20000)
        
        print("\n" + "=" * 80)
        print("🎯 AI ENHANCEMENT BENEFITS:")
        print("   ✅ Context-aware analysis tailored to specific business scenarios")
        print("   ✅ Natural language insights that business stakeholders can understand")
        print("   ✅ Predictive recommendations based on pattern recognition")
        print("   ✅ Strategic guidance for complex operational decisions")
        print("   ✅ Automatic adaptation to changing business conditions")

# Example usage and configuration
if __name__ == "__main__":
    # Initialize with AI capabilities (requires API keys)
    # analyzer = AIEnhancedDeliveryAnalyzer(ai_provider="openai", api_key="your-api-key")
    
    # Initialize without AI (demo mode)
    analyzer = AIEnhancedDeliveryAnalyzer()
    analyzer.demo_ai_capabilities()