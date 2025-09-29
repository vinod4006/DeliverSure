"""
Enhanced DeliverSure - Delivery Failure Analysis System
Complete implementation with all 6 sample use cases
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from collections import defaultdict, Counter
import os

class DeliveryAnalyzer:
    def __init__(self, data_path="data"):
        """Initialize the analyzer with data from CSV files"""
        self.data_path = data_path
        self.orders = None
        self.fleet_logs = None
        self.warehouse_logs = None
        self.external_factors = None
        self.feedback = None
        self.clients = None
        self.warehouses = None
        self.drivers = None
        
        self.load_data()
        self.preprocess_data()
    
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
        # Convert date columns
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
            order = self.orders[self.orders['order_id'] == order_id]
            if not order.empty:
                order = order.iloc[0]
                correlation['order_status'] = order['status']
                correlation['failure_reason'] = order['failure_reason']
                correlation['city'] = order['city']
                correlation['order_date'] = order['order_date']
                correlation['client_id'] = order['client_id']
            
            # Get fleet log details
            fleet_log = self.fleet_logs[self.fleet_logs['order_id'] == order_id]
            if not fleet_log.empty:
                correlation['gps_delay_notes'] = fleet_log.iloc[0]['gps_delay_notes']
                correlation['route_code'] = fleet_log.iloc[0]['route_code']
                correlation['driver_id'] = fleet_log.iloc[0]['driver_id']
            
            # Get warehouse log details
            warehouse_log = self.warehouse_logs[self.warehouse_logs['order_id'] == order_id]
            if not warehouse_log.empty:
                correlation['warehouse_notes'] = warehouse_log.iloc[0]['notes']
                correlation['warehouse_id'] = warehouse_log.iloc[0]['warehouse_id']
            
            # Get external factors
            external = self.external_factors[self.external_factors['order_id'] == order_id]
            if not external.empty:
                correlation['traffic_condition'] = external.iloc[0]['traffic_condition']
                correlation['weather_condition'] = external.iloc[0]['weather_condition']
                correlation['event_type'] = external.iloc[0]['event_type']
            
            # Get customer feedback
            feedback = self.feedback[self.feedback['order_id'] == order_id]
            if not feedback.empty:
                correlation['customer_feedback'] = feedback.iloc[0]['feedback_text']
                correlation['sentiment'] = feedback.iloc[0]['sentiment']
                correlation['rating'] = feedback.iloc[0]['rating']
            
            correlations.append(correlation)
        
        return correlations
    
    def use_case_1_city_delays(self, city, date):
        """Use Case 1: Why were deliveries delayed in city X yesterday?"""
        print(f"\n=== USE CASE 1: Delivery delays in {city} on {date} ===")
        
        # Get orders for the specific city and date
        city_orders = self.orders[
            (self.orders['city'].str.contains(city, case=False, na=False)) &
            (self.orders['order_date'].dt.date == pd.to_datetime(date).date())
        ]
        
        failed_orders = city_orders[city_orders['status'].isin(['Failed', 'Returned'])]
        delayed_orders = city_orders[
            (city_orders['actual_delivery_date'].notna()) &
            (city_orders['actual_delivery_date'] > city_orders['promised_delivery_date'])
        ]
        
        total_orders = len(city_orders)
        total_failures = len(failed_orders)
        total_delays = len(delayed_orders)
        
        print(f"📊 SUMMARY:")
        print(f"   • Total orders in {city}: {total_orders}")
        print(f"   • Failed orders: {total_failures} ({total_failures/total_orders*100:.1f}%)" if total_orders > 0 else "   • Failed orders: 0 (0.0%)")
        print(f"   • Delayed orders: {total_delays} ({total_delays/total_orders*100:.1f}%)" if total_orders > 0 else "   • Delayed orders: 0 (0.0%)")
        
        if total_failures > 0 or total_delays > 0:
            all_problem_orders = pd.concat([failed_orders, delayed_orders]).drop_duplicates(subset=['order_id'])
            correlations = self.correlate_failure_causes(all_problem_orders['order_id'].tolist()[:10])
            
            # Analyze patterns
            external_factors = defaultdict(int)
            warehouse_issues = defaultdict(int)
            fleet_issues = defaultdict(int)
            
            for corr in correlations:
                if corr.get('traffic_condition') and pd.notna(corr['traffic_condition']):
                    external_factors[f"Traffic: {corr['traffic_condition']}"] += 1
                if corr.get('weather_condition') and pd.notna(corr['weather_condition']):
                    external_factors[f"Weather: {corr['weather_condition']}"] += 1
                if corr.get('event_type') and pd.notna(corr['event_type']):
                    external_factors[f"Event: {corr['event_type']}"] += 1
                if corr.get('warehouse_notes') and pd.notna(corr['warehouse_notes']):
                    warehouse_issues[corr['warehouse_notes']] += 1
                if corr.get('gps_delay_notes') and pd.notna(corr['gps_delay_notes']):
                    fleet_issues[corr['gps_delay_notes']] += 1
            
            print(f"\n🌍 ROOT CAUSES IDENTIFIED:")
            if external_factors:
                print("   External Factors:")
                for factor, count in external_factors.items():
                    print(f"     • {factor}: {count} orders affected")
            
            if warehouse_issues:
                print("   Warehouse Issues:")
                for issue, count in warehouse_issues.items():
                    print(f"     • {issue}: {count} orders")
            
            if fleet_issues:
                print("   Fleet Issues:")
                for issue, count in fleet_issues.items():
                    print(f"     • {issue}: {count} orders")
        
        print(f"\n💡 RECOMMENDATIONS:")
        if any('Heavy' in str(k) for k in external_factors.keys()):
            print("   • Adjust delivery windows during heavy traffic periods")
        if any('Rain' in str(k) for k in external_factors.keys()):
            print("   • Implement weather contingency protocols")
        if warehouse_issues:
            print("   • Address warehouse operational inefficiencies")
        if fleet_issues:
            print("   • Improve driver training and route optimization")
        
        return total_orders, total_failures, total_delays
    
    def use_case_2_client_failures(self, client_id, days_back=7):
        """Use Case 2: Why did Client X's orders fail in the past week?"""
        print(f"\n=== USE CASE 2: Client {client_id} order failures (last {days_back} days) ===")
        
        # Get client info
        client_info = self.clients[self.clients['client_id'] == client_id]
        client_name = client_info.iloc[0]['client_name'] if not client_info.empty else f"Client {client_id}"
        print(f"📋 CLIENT: {client_name}")
        
        # Get recent orders for this client
        cutoff_date = datetime.now() - timedelta(days=days_back)
        client_orders = self.orders[
            (self.orders['client_id'] == client_id) &
            (self.orders['order_date'] >= cutoff_date)
        ]
        
        failed_orders = client_orders[client_orders['status'].isin(['Failed', 'Returned'])]
        
        total_orders = len(client_orders)
        total_failures = len(failed_orders)
        
        print(f"📊 CLIENT PERFORMANCE:")
        failure_rate = (total_failures/total_orders*100) if total_orders > 0 else 0
        print(f"   • Total orders: {total_orders}")
        print(f"   • Failed orders: {total_failures} ({failure_rate:.1f}%)")
        
        if total_failures > 0:
            correlations = self.correlate_failure_causes(failed_orders['order_id'].tolist())
            
            failure_patterns = Counter()
            affected_locations = Counter()
            
            for corr in correlations:
                if corr.get('failure_reason') and pd.notna(corr['failure_reason']):
                    failure_patterns[corr['failure_reason']] += 1
                if corr.get('city'):
                    affected_locations[corr['city']] += 1
            
            print(f"\n🔍 FAILURE PATTERN ANALYSIS:")
            for pattern, count in failure_patterns.most_common():
                print(f"   • {pattern}: {count} orders ({count/total_failures*100:.1f}%)")
            
            print(f"\n📍 GEOGRAPHIC IMPACT:")
            for location, count in affected_locations.most_common():
                print(f"   • {location}: {count} failures")
        
        print(f"\n💡 CLIENT-SPECIFIC RECOMMENDATIONS:")
        if total_failures == 0:
            print("   ✅ Excellent performance! Maintain current service levels.")
        else:
            print("   • Conduct joint review with client to improve address data quality")
            print("   • Consider dedicated route optimization for this client")
            print("   • Implement proactive communication during high-risk periods")
        
        return total_orders, total_failures
    
    def use_case_3_warehouse_failures(self, warehouse_id, month):
        """Use Case 3: Top reasons for delivery failures linked to Warehouse B in August"""
        print(f"\n=== USE CASE 3: Warehouse {warehouse_id} failure analysis - {month} ===")
        
        # Get warehouse info
        warehouse_info = self.warehouses[self.warehouses['warehouse_id'] == warehouse_id]
        if not warehouse_info.empty:
            warehouse_name = warehouse_info.iloc[0]['warehouse_name']
            warehouse_city = warehouse_info.iloc[0]['city']
            print(f"🏭 WAREHOUSE: {warehouse_name} ({warehouse_city})")
        
        # Filter orders by warehouse and month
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
        
        total_orders = len(warehouse_orders)
        total_failures = len(failed_orders)
        
        print(f"📊 WAREHOUSE PERFORMANCE:")
        failure_rate = (total_failures/total_orders*100) if total_orders > 0 else 0
        print(f"   • Total orders processed: {total_orders}")
        print(f"   • Failed deliveries: {total_failures} ({failure_rate:.1f}%)")
        
        if total_failures > 0:
            correlations = self.correlate_failure_causes(failed_orders['order_id'].tolist())
            
            # Categorize failures
            failure_categories = {
                'Warehouse Operations': Counter(),
                'Transportation': Counter(),
                'External Factors': Counter(),
                'Customer Issues': Counter()
            }
            
            for corr in correlations:
                # Warehouse issues
                if corr.get('warehouse_notes') and pd.notna(corr['warehouse_notes']):
                    failure_categories['Warehouse Operations'][corr['warehouse_notes']] += 1
                
                # Fleet issues
                if corr.get('gps_delay_notes') and pd.notna(corr['gps_delay_notes']):
                    failure_categories['Transportation'][corr['gps_delay_notes']] += 1
                
                # External factors
                if corr.get('weather_condition') and pd.notna(corr['weather_condition']):
                    failure_categories['External Factors'][f"Weather: {corr['weather_condition']}"] += 1
                if corr.get('traffic_condition') and pd.notna(corr['traffic_condition']):
                    failure_categories['External Factors'][f"Traffic: {corr['traffic_condition']}"] += 1
                
                # Customer issues (inferred from feedback)
                if corr.get('customer_feedback') and 'address' in str(corr.get('customer_feedback', '')).lower():
                    failure_categories['Customer Issues']['Address issues'] += 1
            
            print(f"\n📈 FAILURE BREAKDOWN BY CATEGORY:")
            for category, issues in failure_categories.items():
                if issues:
                    print(f"   {category}:")
                    for issue, count in issues.most_common(3):
                        print(f"     • {issue}: {count} orders")
        
        print(f"\n🎯 TARGETED IMPROVEMENTS:")
        print("   • Implement automated quality checks in picking process")
        print("   • Enhance inventory management systems")
        print("   • Improve coordination with transportation teams")
        
        return total_orders, total_failures
    
    def use_case_4_city_comparison(self, city_a, city_b, month):
        """Use Case 4: Compare delivery failure causes between City A and City B last month"""
        print(f"\n=== USE CASE 4: Comparing {city_a} vs {city_b} - {month} ===")
        
        month_start = pd.to_datetime(f"2025-{month}-01")
        month_end = pd.to_datetime(f"2025-{month}-31")
        
        comparison_data = {}
        
        for city in [city_a, city_b]:
            city_orders = self.orders[
                (self.orders['city'].str.contains(city, case=False, na=False)) &
                (self.orders['order_date'] >= month_start) &
                (self.orders['order_date'] <= month_end)
            ]
            
            failed_orders = city_orders[city_orders['status'].isin(['Failed', 'Returned'])]
            
            total_orders = len(city_orders)
            total_failures = len(failed_orders)
            failure_rate = (total_failures/total_orders*100) if total_orders > 0 else 0
            
            # Analyze failure reasons
            failure_reasons = Counter()
            if not failed_orders.empty:
                correlations = self.correlate_failure_causes(failed_orders['order_id'].tolist()[:20])
                for corr in correlations:
                    if corr.get('failure_reason') and pd.notna(corr['failure_reason']):
                        failure_reasons[corr['failure_reason']] += 1
            
            comparison_data[city] = {
                'total_orders': total_orders,
                'failed_orders': total_failures,
                'failure_rate': failure_rate,
                'failure_reasons': failure_reasons
            }
            
            print(f"\n📊 {city.upper()} PERFORMANCE:")
            print(f"   • Total orders: {total_orders}")
            print(f"   • Failed orders: {total_failures} ({failure_rate:.1f}%)")
            if failure_reasons:
                print("   • Top failure reasons:")
                for reason, count in failure_reasons.most_common(3):
                    print(f"     - {reason}: {count} orders")
        
        # Generate comparison insights
        print(f"\n🔄 COMPARATIVE ANALYSIS:")
        if comparison_data[city_a]['failure_rate'] > comparison_data[city_b]['failure_rate']:
            better_city = city_b
            worse_city = city_a
        else:
            better_city = city_a
            worse_city = city_b
        
        rate_diff = abs(comparison_data[city_a]['failure_rate'] - comparison_data[city_b]['failure_rate'])
        print(f"   • {better_city} performs {rate_diff:.1f}% better than {worse_city}")
        
        print(f"\n💡 STRATEGIC RECOMMENDATIONS:")
        print(f"   • Apply {better_city}'s best practices to {worse_city}")
        print("   • Investigate infrastructure differences between cities")
        print("   • Consider resource reallocation based on performance gaps")
        
        return comparison_data
    
    def use_case_5_festival_period_analysis(self, festival_period_start, festival_period_end):
        """Use Case 5: Delivery failure causes during festival period and preparation"""
        print(f"\n=== USE CASE 5: Festival period analysis ({festival_period_start} to {festival_period_end}) ===")
        
        start_date = pd.to_datetime(festival_period_start)
        end_date = pd.to_datetime(festival_period_end)
        
        festival_orders = self.orders[
            (self.orders['order_date'] >= start_date) &
            (self.orders['order_date'] <= end_date)
        ]
        
        failed_orders = festival_orders[festival_orders['status'].isin(['Failed', 'Returned'])]
        
        total_orders = len(festival_orders)
        total_failures = len(failed_orders)
        
        print(f"🎉 FESTIVAL PERIOD IMPACT:")
        failure_rate = (total_failures/total_orders*100) if total_orders > 0 else 0
        print(f"   • Total orders during festival: {total_orders}")
        print(f"   • Failed deliveries: {total_failures} ({failure_rate:.1f}%)")
        
        if total_failures > 0:
            correlations = self.correlate_failure_causes(failed_orders['order_id'].tolist()[:30])
            
            # Analyze festival-specific patterns
            volume_issues = Counter()
            capacity_issues = Counter()
            operational_issues = Counter()
            
            for corr in correlations:
                if corr.get('warehouse_notes') and pd.notna(corr['warehouse_notes']):
                    if 'delay' in str(corr['warehouse_notes']).lower():
                        capacity_issues['Warehouse capacity constraints'] += 1
                    else:
                        operational_issues[corr['warehouse_notes']] += 1
                
                if corr.get('gps_delay_notes') and pd.notna(corr['gps_delay_notes']):
                    if 'congestion' in str(corr['gps_delay_notes']).lower():
                        volume_issues['Traffic congestion'] += 1
                    else:
                        operational_issues[corr['gps_delay_notes']] += 1
            
            print(f"\n🔍 FESTIVAL-SPECIFIC CHALLENGES:")
            if volume_issues:
                print("   Volume-related issues:")
                for issue, count in volume_issues.items():
                    print(f"     • {issue}: {count} orders")
            
            if capacity_issues:
                print("   Capacity constraints:")
                for issue, count in capacity_issues.items():
                    print(f"     • {issue}: {count} orders")
        
        print(f"\n🎯 FESTIVAL PREPARATION STRATEGY:")
        print("   PRE-FESTIVAL (2 weeks before):")
        print("     • Increase warehouse staffing by 30-40%")
        print("     • Pre-position inventory in high-demand areas")
        print("     • Negotiate extended delivery windows with clients")
        
        print("   DURING FESTIVAL:")
        print("     • Activate backup transportation capacity")
        print("     • Implement dynamic routing to avoid congestion")
        print("     • Set up real-time monitoring dashboards")
        
        print("   POST-FESTIVAL:")
        print("     • Conduct performance review and lessons learned")
        print("     • Update capacity planning models")
        
        return total_orders, total_failures
    
    def use_case_6_capacity_planning(self, new_client_orders_per_month=20000):
        """Use Case 6: Impact assessment of onboarding a major new client"""
        print(f"\n=== USE CASE 6: Capacity planning for +{new_client_orders_per_month:,} monthly orders ===")
        
        # Analyze current performance baseline
        current_month_orders = self.orders[
            self.orders['order_date'] >= (datetime.now() - timedelta(days=30))
        ]
        
        current_total = len(current_month_orders)
        current_failures = len(current_month_orders[current_month_orders['status'].isin(['Failed', 'Returned'])])
        current_failure_rate = (current_failures/current_total*100) if current_total > 0 else 0
        
        print(f"📊 CURRENT BASELINE:")
        print(f"   • Monthly orders: {current_total:,}")
        print(f"   • Current failure rate: {current_failure_rate:.1f}%")
        
        # Calculate capacity impact
        projected_total = current_total + new_client_orders_per_month
        capacity_increase = (new_client_orders_per_month / current_total * 100) if current_total > 0 else 0
        
        print(f"\n📈 PROJECTED IMPACT:")
        print(f"   • New total monthly orders: {projected_total:,}")
        print(f"   • Capacity increase: {capacity_increase:.1f}%")
        
        # Analyze current failure patterns to predict risks
        recent_failures = current_month_orders[current_month_orders['status'].isin(['Failed', 'Returned'])]
        if not recent_failures.empty:
            correlations = self.correlate_failure_causes(recent_failures['order_id'].tolist()[:50])
            
            # Identify capacity-sensitive failure points
            warehouse_capacity_issues = 0
            fleet_capacity_issues = 0
            
            for corr in correlations:
                if corr.get('warehouse_notes') and 'delay' in str(corr.get('warehouse_notes', '')).lower():
                    warehouse_capacity_issues += 1
                if corr.get('gps_delay_notes') and 'congestion' in str(corr.get('gps_delay_notes', '')).lower():
                    fleet_capacity_issues += 1
            
            print(f"\n⚠️ RISK ASSESSMENT:")
            print(f"   • Warehouse capacity stress indicators: {warehouse_capacity_issues} cases")
            print(f"   • Fleet capacity stress indicators: {fleet_capacity_issues} cases")
            
            # Project failure rate under increased load
            if warehouse_capacity_issues > 5 or fleet_capacity_issues > 5:
                projected_failure_rate = current_failure_rate * 1.5  # Assume 50% increase
                print(f"   • Projected failure rate under load: {projected_failure_rate:.1f}%")
            else:
                projected_failure_rate = current_failure_rate * 1.2  # Assume 20% increase
                print(f"   • Projected failure rate under load: {projected_failure_rate:.1f}%")
        
        print(f"\n🛡️ MITIGATION STRATEGY:")
        print("   IMMEDIATE REQUIREMENTS (Month 1):")
        print("     • Increase warehouse capacity by 25-30%")
        print("     • Add 15-20 additional delivery vehicles")
        print("     • Hire and train 40-50 additional staff")
        
        print("   INFRASTRUCTURE UPGRADES (Months 2-3):")
        print("     • Implement advanced warehouse management system")
        print("     • Deploy AI-powered route optimization")
        print("     • Set up dedicated customer service team for new client")
        
        print("   MONITORING & OPTIMIZATION (Ongoing):")
        print("     • Weekly performance reviews for first 6 months")
        print("     • Implement predictive analytics for demand forecasting")
        print("     • Establish escalation protocols for capacity breaches")
        
        return {
            'current_orders': current_total,
            'projected_orders': projected_total,
            'capacity_increase': capacity_increase,
            'current_failure_rate': current_failure_rate
        }
    
    def run_comprehensive_analysis(self):
        """Run all 6 use cases for comprehensive demonstration"""
        print("🚀 DELIVERSURE - COMPREHENSIVE DELIVERY FAILURE ANALYSIS")
        print("=" * 80)
        
        try:
            # Use Case 1: City delays
            self.use_case_1_city_delays("Mumbai", "2025-04-23")
            
            # Use Case 2: Client failures
            self.use_case_2_client_failures(337, 7)
            
            # Use Case 3: Warehouse failures
            self.use_case_3_warehouse_failures(9, "08")
            
            # Use Case 4: City comparison
            self.use_case_4_city_comparison("Mumbai", "Delhi", "07")
            
            # Use Case 5: Festival period analysis
            self.use_case_5_festival_period_analysis("2025-08-01", "2025-08-15")
            
            # Use Case 6: Capacity planning
            self.use_case_6_capacity_planning(20000)
            
        except Exception as e:
            print(f"Error during analysis: {e}")
            import traceback
            traceback.print_exc()
        
        print("\n" + "=" * 80)
        print("✅ COMPREHENSIVE ANALYSIS COMPLETE!")
        print("\n🎯 SYSTEM CAPABILITIES DEMONSTRATED:")
        print("   ✓ Multi-source data aggregation and correlation")
        print("   ✓ Pattern recognition across operational domains")
        print("   ✓ Human-readable narrative generation")
        print("   ✓ Actionable business recommendations")
        print("   ✓ Predictive capacity planning")
        print("   ✓ Comparative performance analysis")

if __name__ == "__main__":
    # Initialize and run the comprehensive analyzer
    analyzer = DeliveryAnalyzer()
    analyzer.run_comprehensive_analysis()