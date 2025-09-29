"""
DeliverSure - Delivery Failure Analysis System
A simple program to aggregate delivery data and provide insights into failure causes.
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
    
    def get_failed_orders(self, date_filter=None, city_filter=None, client_filter=None):
        """Get failed orders with optional filters"""
        failed_orders = self.orders[self.orders['status'].isin(['Failed', 'Returned'])]
        
        if date_filter:
            failed_orders = failed_orders[failed_orders['order_date'].dt.date == date_filter]
        if city_filter:
            failed_orders = failed_orders[failed_orders['city'].str.contains(city_filter, case=False, na=False)]
        if client_filter:
            failed_orders = failed_orders[failed_orders['client_id'] == client_filter]
        
        return failed_orders
    
    def correlate_failure_causes(self, order_ids):
        """Correlate failure causes across different data sources"""
        correlations = []
        
        for order_id in order_ids:
            correlation = {'order_id': order_id}
            
            # Get order details
            order = self.orders[self.orders['order_id'] == order_id].iloc[0] if len(self.orders[self.orders['order_id'] == order_id]) > 0 else None
            if order is not None:
                correlation['order_status'] = order['status']
                correlation['failure_reason'] = order['failure_reason']
                correlation['city'] = order['city']
                correlation['order_date'] = order['order_date']
            
            # Get fleet log details
            fleet_log = self.fleet_logs[self.fleet_logs['order_id'] == order_id]
            if not fleet_log.empty:
                correlation['gps_delay_notes'] = fleet_log.iloc[0]['gps_delay_notes']
                correlation['route_code'] = fleet_log.iloc[0]['route_code']
            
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
    
    def analyze_city_delays(self, city, date):
        """Use Case 1: Why were deliveries delayed in city X yesterday?"""
        print(f"\n=== ANALYSIS: Delivery delays in {city} on {date} ===")
        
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
        print(f"   • Failed orders: {total_failures} ({total_failures/total_orders*100:.1f}%)")
        print(f"   • Delayed orders: {total_delays} ({total_delays/total_orders*100:.1f}%)")
        
        # Analyze failure reasons
        if not failed_orders.empty:
            failure_reasons = failed_orders['failure_reason'].value_counts()
            print(f"\n🔍 TOP FAILURE REASONS:")
            for reason, count in failure_reasons.items():
                if pd.notna(reason):
                    print(f"   • {reason}: {count} orders")
        
        # Correlate with external factors
        all_problem_orders = pd.concat([failed_orders, delayed_orders]).drop_duplicates(subset=['order_id'])
        correlations = self.correlate_failure_causes(all_problem_orders['order_id'].tolist()[:10])  # Limit for demo
        
        # Analyze patterns
        external_factors = defaultdict(int)
        warehouse_issues = defaultdict(int)
        fleet_issues = defaultdict(int)
        
        for corr in correlations:
            if corr.get('traffic_condition'):
                external_factors[f"Traffic: {corr['traffic_condition']}"] += 1
            if corr.get('weather_condition'):
                external_factors[f"Weather: {corr['weather_condition']}"] += 1
            if corr.get('event_type'):
                external_factors[f"Event: {corr['event_type']}"] += 1
            if corr.get('warehouse_notes') and pd.notna(corr['warehouse_notes']):
                warehouse_issues[corr['warehouse_notes']] += 1
            if corr.get('gps_delay_notes') and pd.notna(corr['gps_delay_notes']):
                fleet_issues[corr['gps_delay_notes']] += 1
        
        print(f"\n🌍 EXTERNAL FACTORS:")
        for factor, count in external_factors.items():
            print(f"   • {factor}: {count} orders affected")
        
        print(f"\n🏭 WAREHOUSE ISSUES:")
        for issue, count in warehouse_issues.items():
            print(f"   • {issue}: {count} orders")
        
        print(f"\n🚛 FLEET ISSUES:")
        for issue, count in fleet_issues.items():
            print(f"   • {issue}: {count} orders")
        
        # Generate recommendations
        print(f"\n💡 RECOMMENDATIONS:")
        if external_factors.get('Traffic: Heavy', 0) > 0:
            print("   • Consider adjusting delivery time windows during heavy traffic periods")
        if warehouse_issues.get('Stock delay on item', 0) > 0:
            print("   • Review inventory management for frequently out-of-stock items")
        if fleet_issues.get('Address not found', 0) > 0:
            print("   • Implement address verification system before dispatch")
        if external_factors.get('Weather: Rain', 0) > 0:
            print("   • Prepare contingency plans for adverse weather conditions")
        
        return {
            'total_orders': total_orders,
            'failed_orders': total_failures,
            'delayed_orders': total_delays,
            'failure_reasons': failure_reasons.to_dict() if not failed_orders.empty else {},
            'external_factors': dict(external_factors),
            'warehouse_issues': dict(warehouse_issues),
            'fleet_issues': dict(fleet_issues)
        }
    
    def analyze_client_failures(self, client_id, days_back=7):
        """Use Case 2: Why did Client X's orders fail in the past week?"""
        print(f"\n=== ANALYSIS: Client {client_id} order failures (last {days_back} days) ===")
        
        # Get client info
        client_info = self.clients[self.clients['client_id'] == client_id]
        if not client_info.empty:
            client_name = client_info.iloc[0]['client_name']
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
        
        print(f"📊 SUMMARY:")
        print(f"   • Total orders (last {days_back} days): {total_orders}")
        failure_rate = (total_failures/total_orders*100) if total_orders > 0 else 0
        print(f"   • Failed orders: {total_failures} ({failure_rate:.1f}%)")
        
        if total_failures == 0:
            print("✅ No failed orders for this client in the specified period!")
            return
        
        # Analyze failure patterns
        correlations = self.correlate_failure_causes(failed_orders['order_id'].tolist())
        
        failure_reasons = Counter()
        cities_affected = Counter()
        warehouse_issues = Counter()
        
        for corr in correlations:
            if corr.get('failure_reason') and pd.notna(corr['failure_reason']):
                failure_reasons[corr['failure_reason']] += 1
            if corr.get('city'):
                cities_affected[corr['city']] += 1
            if corr.get('warehouse_notes') and pd.notna(corr['warehouse_notes']):
                warehouse_issues[corr['warehouse_notes']] += 1
        
        print(f"\n🔍 FAILURE ANALYSIS:")
        print("   Top failure reasons:")
        for reason, count in failure_reasons.most_common(3):
            print(f"     • {reason}: {count} orders")
        
        print("   Cities most affected:")
        for city, count in cities_affected.most_common(3):
            print(f"     • {city}: {count} failures")
        
        if warehouse_issues:
            print("   Warehouse issues:")
            for issue, count in warehouse_issues.most_common(3):
                print(f"     • {issue}: {count} orders")
        
        print(f"\n💡 RECOMMENDATIONS:")
        if failure_reasons.get('Address not found', 0) > 0:
            print("   • Work with client to improve address data quality")
        if failure_reasons.get('Stockout', 0) > 0:
            print("   • Review demand forecasting for this client's popular items")
        if len(cities_affected) > 1:
            print("   • Consider consolidating shipments to optimize routes")
        
        return {
            'client_name': client_name if not client_info.empty else f"Client {client_id}",
            'total_orders': total_orders,
            'failed_orders': total_failures,
            'failure_reasons': dict(failure_reasons),
            'cities_affected': dict(cities_affected),
            'warehouse_issues': dict(warehouse_issues)
        }
    
    def analyze_warehouse_failures(self, warehouse_id, month):
        """Use Case 3: Explain the top reasons for delivery failures linked to Warehouse B in August"""
        print(f"\n=== ANALYSIS: Warehouse {warehouse_id} failures in {month} ===")
        
        # Get warehouse info
        warehouse_info = self.warehouses[self.warehouses['warehouse_id'] == warehouse_id]
        if not warehouse_info.empty:
            warehouse_name = warehouse_info.iloc[0]['warehouse_name']
            warehouse_city = warehouse_info.iloc[0]['city']
            print(f"🏭 WAREHOUSE: {warehouse_name} ({warehouse_city})")
        
        # Filter orders by warehouse (via warehouse_logs) and month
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
        
        print(f"📊 SUMMARY:")
        print(f"   • Total orders from warehouse: {total_orders}")
        failure_rate = (total_failures/total_orders*100) if total_orders > 0 else 0
        print(f"   • Failed orders: {total_failures} ({failure_rate:.1f}%)")
        
        if total_failures == 0:
            print("✅ No failed orders from this warehouse in the specified period!")
            return
        
        # Deep dive into failure causes
        correlations = self.correlate_failure_causes(failed_orders['order_id'].tolist())
        
        failure_categories = {
            'warehouse_issues': Counter(),
            'fleet_issues': Counter(),
            'external_factors': Counter(),
            'system_issues': Counter()
        }
        
        for corr in correlations:
            # Warehouse-related issues
            if corr.get('warehouse_notes') and pd.notna(corr['warehouse_notes']):
                failure_categories['warehouse_issues'][corr['warehouse_notes']] += 1
            
            # Fleet-related issues
            if corr.get('gps_delay_notes') and pd.notna(corr['gps_delay_notes']):
                failure_categories['fleet_issues'][corr['gps_delay_notes']] += 1
            
            # External factors
            if corr.get('traffic_condition') or corr.get('weather_condition') or corr.get('event_type'):
                factors = []
                if corr.get('traffic_condition'): factors.append(f"Traffic: {corr['traffic_condition']}")
                if corr.get('weather_condition'): factors.append(f"Weather: {corr['weather_condition']}")
                if corr.get('event_type'): factors.append(f"Event: {corr['event_type']}")
                for factor in factors:
                    failure_categories['external_factors'][factor] += 1
            
            # System issues (inferred from failure reasons)
            if corr.get('failure_reason') and 'system' in str(corr.get('failure_reason', '')).lower():
                failure_categories['system_issues'][corr['failure_reason']] += 1
        
        print(f"\n🔍 DETAILED FAILURE ANALYSIS:")
        
        print("   🏭 Warehouse Issues:")
        for issue, count in failure_categories['warehouse_issues'].most_common(5):
            print(f"     • {issue}: {count} orders")
        
        print("   🚛 Fleet Issues:")
        for issue, count in failure_categories['fleet_issues'].most_common(5):
            print(f"     • {issue}: {count} orders")
        
        print("   🌍 External Factors:")
        for factor, count in failure_categories['external_factors'].most_common(5):
            print(f"     • {factor}: {count} orders")
        
        print(f"\n💡 TARGETED RECOMMENDATIONS:")
        if failure_categories['warehouse_issues'].get('Stock delay on item', 0) > 0:
            print("   • Implement better inventory management system")
            print("   • Consider automated reorder points for fast-moving items")
        
        if failure_categories['warehouse_issues'].get('Slow packing', 0) > 0:
            print("   • Review packing processes and provide staff training")
            print("   • Consider automation for high-volume items")
        
        if failure_categories['fleet_issues'].get('Address not found', 0) > 0:
            print("   • Implement address validation before dispatch")
            print("   • Provide GPS devices with updated maps to drivers")
        
        return {
            'warehouse_name': warehouse_name if not warehouse_info.empty else f"Warehouse {warehouse_id}",
            'total_orders': total_orders,
            'failed_orders': total_failures,
            'failure_categories': {k: dict(v) for k, v in failure_categories.items()}
        }
    
    def run_sample_analysis(self):
        """Run sample analyses for demonstration"""
        print("🚀 DELIVERSURE - DELIVERY FAILURE ANALYSIS SYSTEM")
        print("=" * 60)
        
        # Sample Use Case 1: City delays
        self.analyze_city_delays("Mumbai", "2025-04-23")
        
        # Sample Use Case 2: Client failures
        self.analyze_client_failures(337, 7)
        
        # Sample Use Case 3: Warehouse failures
        self.analyze_warehouse_failures(9, "08")
        
        print("\n" + "=" * 60)
        print("✅ Analysis complete! System demonstrates ability to:")
        print("   • Aggregate data from multiple sources")
        print("   • Correlate events across different domains")
        print("   • Provide human-readable insights")
        print("   • Generate actionable recommendations")

if __name__ == "__main__":
    # Initialize and run the analyzer
    analyzer = DeliveryAnalyzer()
    analyzer.run_sample_analysis()