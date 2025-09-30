"""
DeliverSure Interactive AI System
=================================

Interactive menu-driven interface for delivery failure analysis with AI insights.
Users can explore sample use cases and run custom analyses with their own inputs.
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from collections import defaultdict, Counter
import json
import os
import sys

# Import our existing AI-enhanced analyzer with error handling
try:
    from ai_enhanced_analyzer import AIEnhancedDeliveryAnalyzer
    ANALYZER_AVAILABLE = True
except ImportError as e:
    print(f"⚠️ Could not import AI analyzer: {e}")
    print("Running in basic mode...")
    ANALYZER_AVAILABLE = False

class InteractiveDeliverSure:
    def __init__(self):
        """Initialize the interactive system"""
        self.analyzer = None
        self.available_cities = []
        self.available_warehouses = []
        self.date_range = {}
        
        # Sample use cases with pre-configured parameters
        self.sample_use_cases = {
            1: {
                'title': 'City Delay Analysis',
                'description': 'Analyze delivery failures in a specific city on a date',
                'sample': {'city': 'Mumbai', 'date': '2025-04-23'},
                'custom_inputs': ['city', 'date'],
                'method': 'city_analysis'
            },
            2: {
                'title': 'Warehouse Performance Analysis',
                'description': 'Deep-dive into warehouse operational issues',
                'sample': {'warehouse_id': 9, 'month': '08'},
                'custom_inputs': ['warehouse_id', 'month'],
                'method': 'warehouse_analysis'
            },
            3: {
                'title': 'Capacity Planning Analysis',
                'description': 'Assess impact of additional order volume',
                'sample': {'additional_orders': 20000},
                'custom_inputs': ['additional_orders'],
                'method': 'capacity_planning'
            },
            4: {
                'title': 'Client Performance Analysis',
                'description': 'Analyze specific client delivery patterns',
                'sample': {'client_id': 337, 'period_days': 30},
                'custom_inputs': ['client_id', 'period_days'],
                'method': 'client_analysis'
            },
            5: {
                'title': 'Festival Impact Analysis',
                'description': 'Study delivery performance during festival periods',
                'sample': {'start_date': '2025-08-01', 'end_date': '2025-08-15'},
                'custom_inputs': ['start_date', 'end_date'],
                'method': 'festival_analysis'
            },
            6: {
                'title': 'Comparative City Analysis',
                'description': 'Compare delivery performance between two cities',
                'sample': {'city1': 'Mumbai', 'city2': 'Delhi', 'period_days': 30},
                'custom_inputs': ['city1', 'city2', 'period_days'],
                'method': 'comparative_analysis'
            }
        }
    
    def initialize_system(self):
        """Initialize the analyzer and gather system information"""
        print("🚀 INITIALIZING DELIVERSURE INTERACTIVE SYSTEM...")
        print("=" * 60)
        
        if not ANALYZER_AVAILABLE:
            print("❌ AI analyzer not available. Please check dependencies.")
            return False
        
        try:
            self.analyzer = AIEnhancedDeliveryAnalyzer()
            self._gather_system_info()
            print("✅ System ready for interactive analysis!")
            return True
        except Exception as e:
            print(f"❌ System initialization failed: {e}")
            return False
    
    def _gather_system_info(self):
        """Gather available options from the data"""
        # Get available cities
        self.available_cities = sorted(self.analyzer.orders['city'].dropna().unique().tolist())
        
        # Get available warehouses
        self.available_warehouses = sorted(self.analyzer.warehouses['warehouse_id'].tolist())
        
        # Get date range
        min_date = self.analyzer.orders['order_date'].min()
        max_date = self.analyzer.orders['order_date'].max()
        self.date_range = {
            'min': min_date.strftime('%Y-%m-%d') if pd.notna(min_date) else '2025-01-01',
            'max': max_date.strftime('%Y-%m-%d') if pd.notna(max_date) else '2025-12-31'
        }
    
    def run(self):
        """Main interactive loop"""
        if not self.initialize_system():
            return
        
        print("\n" + "=" * 60)
        self.show_welcome()
        
        while True:
            choice = self.show_main_menu()
            
            if choice == '1':
                self.sample_use_cases_menu()
            elif choice == '2':
                self.custom_analysis_menu()
            elif choice == '3':
                self.show_architecture()
            elif choice == '4':
                self.show_exit_message()
                break
            else:
                print("❌ Invalid choice. Please select 1-4.")
    
    def show_welcome(self):
        """Display welcome message"""
        print("🤖 DELIVERSURE INTERACTIVE AI SYSTEM")
        print("=" * 60)
        print("Welcome to the intelligent delivery failure analysis system!")
        print("Explore pre-configured demos or run custom analyses with your inputs.")
        print()
        
        # Show system status
        ai_status = "✅ AI-Enhanced" if self.analyzer.ai_client else "⚠️ Demo Mode"
        print(f"🔧 System Status: {ai_status}")
        print(f"📊 Data Loaded: {len(self.analyzer.orders):,} orders across {len(self.available_cities)} cities")
        print(f"🏭 Warehouses: {len(self.available_warehouses)} available")
        print(f"📅 Date Range: {self.date_range['min']} to {self.date_range['max']}")
    
    def show_main_menu(self):
        """Display main menu and get user choice"""
        print("\n" + "=" * 60)
        print("📋 MAIN MENU:")
        print("[1] View Sample Use Cases & Run Demos")
        print("[2] Custom Analysis with Your Inputs")
        print("[3] View System Architecture")
        print("[4] Exit")
        print()
        return input("👉 Your choice (1-4): ").strip()
    
    def sample_use_cases_menu(self):
        """Handle sample use cases menu"""
        while True:
            print("\n" + "=" * 60)
            print("📊 SAMPLE USE CASES AVAILABLE:")
            
            for num, case in self.sample_use_cases.items():
                sample_params = case['sample']
                param_str = ", ".join([f"{k}={v}" for k, v in sample_params.items()])
                print(f"[{num}] {case['title']} - {case['description']}")
                print(f"    Sample: {param_str}")
                print()
            
            print("[7] Back to Main Menu")
            print()
            choice = input("👉 Select use case to demo (1-7): ").strip()
            
            if choice == '7':
                break
            elif choice in ['1', '2', '3', '4', '5', '6']:
                case_num = int(choice)
                self.run_sample_demo(case_num)
                self.offer_custom_version(case_num)
            else:
                print("❌ Invalid choice. Please select 1-7.")
    
    def run_sample_demo(self, case_num):
        """Run a sample demo for the specified use case"""
        case = self.sample_use_cases[case_num]
        print(f"\n🚀 Running Demo: {case['title']}")
        print("=" * 60)
        
        sample_params = case['sample']
        method_name = case['method']
        
        try:
            if method_name == 'city_analysis':
                self.analyzer.ai_enhanced_city_analysis(sample_params['city'], sample_params['date'])
            elif method_name == 'warehouse_analysis':
                self.analyzer.ai_enhanced_warehouse_analysis(sample_params['warehouse_id'], sample_params['month'])
            elif method_name == 'capacity_planning':
                self.analyzer.ai_enhanced_capacity_planning(sample_params['additional_orders'])
            elif method_name == 'client_analysis':
                self.run_client_analysis(sample_params['client_id'], sample_params['period_days'])
            elif method_name == 'festival_analysis':
                self.run_festival_analysis(sample_params['start_date'], sample_params['end_date'])
            elif method_name == 'comparative_analysis':
                self.run_comparative_analysis(sample_params['city1'], sample_params['city2'], sample_params['period_days'])
        except Exception as e:
            print(f"❌ Demo failed: {e}")
    
    def offer_custom_version(self, case_num):
        """Offer to run custom version of the demo"""
        case = self.sample_use_cases[case_num]
        print(f"\n✨ Demo completed! Would you like to:")
        print(f"[1] Try {case['title']} with your own inputs")
        print("[2] Run another sample demo")
        print("[3] Back to main menu")
        print()
        choice = input("👉 Your choice (1-3): ").strip()
        
        if choice == '1':
            self.run_custom_analysis_for_case(case_num)
        elif choice == '2':
            return  # Go back to sample menu
        elif choice == '3':
            return  # Will exit to main menu
    
    def run_custom_analysis_for_case(self, case_num):
        """Run custom analysis for a specific use case"""
        case = self.sample_use_cases[case_num]
        print(f"\n🎯 CUSTOM {case['title'].upper()}")
        print("=" * 60)
        
        inputs = {}
        for input_name in case['custom_inputs']:
            value = self.get_user_input(input_name)
            if value is None:  # User cancelled
                return
            inputs[input_name] = value
        
        # Run the analysis with custom inputs
        try:
            method_name = case['method']
            if method_name == 'city_analysis':
                self.analyzer.ai_enhanced_city_analysis(inputs['city'], inputs['date'])
            elif method_name == 'warehouse_analysis':
                self.analyzer.ai_enhanced_warehouse_analysis(inputs['warehouse_id'], inputs['month'])
            elif method_name == 'capacity_planning':
                self.analyzer.ai_enhanced_capacity_planning(inputs['additional_orders'])
            elif method_name == 'client_analysis':
                self.run_client_analysis(inputs['client_id'], inputs['period_days'])
            elif method_name == 'festival_analysis':
                self.run_festival_analysis(inputs['start_date'], inputs['end_date'])
            elif method_name == 'comparative_analysis':
                self.run_comparative_analysis(inputs['city1'], inputs['city2'], inputs['period_days'])
        except Exception as e:
            print(f"❌ Analysis failed: {e}")
    
    def custom_analysis_menu(self):
        """Handle custom analysis menu"""
        while True:
            print("\n" + "=" * 60)
            print("🎯 CUSTOM ANALYSIS MENU:")
            print("[1] City Delay Analysis")
            print("[2] Warehouse Performance Analysis")
            print("[3] Capacity Planning Analysis")
            print("[4] Client Performance Analysis")
            print("[5] Festival Impact Analysis")
            print("[6] Comparative City Analysis")
            print("[7] Back to Main Menu")
            print()
            choice = input("👉 Select analysis type (1-7): ").strip()
            
            if choice == '7':
                break
            elif choice in ['1', '2', '3', '4', '5', '6']:
                case_num = int(choice)
                self.run_custom_analysis_for_case(case_num)
            else:
                print("❌ Invalid choice. Please select 1-7.")
    
    def get_user_input(self, input_name):
        """Get and validate user input for different parameter types"""
        if input_name == 'city':
            return self.get_city_input()
        elif input_name == 'date':
            return self.get_date_input()
        elif input_name == 'warehouse_id':
            return self.get_warehouse_input()
        elif input_name == 'month':
            return self.get_month_input()
        elif input_name == 'additional_orders':
            return self.get_number_input("additional orders", 1, 100000)
        elif input_name == 'client_id':
            return self.get_number_input("client ID", 1, 1000)
        elif input_name == 'period_days':
            return self.get_number_input("period in days", 1, 365)
        elif input_name == 'start_date':
            return self.get_date_input("start date")
        elif input_name == 'end_date':
            return self.get_date_input("end date")
        elif input_name == 'city1':
            return self.get_city_input("first city")
        elif input_name == 'city2':
            return self.get_city_input("second city")
    
    def get_city_input(self, prompt="city"):
        """Get city input with suggestions"""
        print(f"\n📍 Available cities (showing first 10): {', '.join(self.available_cities[:10])}...")
        print(f"💡 Tip: Type city name or part of it")
        
        while True:
            city = input(f"👉 Enter {prompt} name: ").strip()
            if not city:
                return None
            
            # Find matching cities (case insensitive)
            matches = [c for c in self.available_cities if city.lower() in c.lower()]
            
            if matches:
                if len(matches) == 1:
                    return matches[0]
                else:
                    print(f"🔍 Multiple matches found: {', '.join(matches[:5])}...")
                    exact_match = [c for c in matches if c.lower() == city.lower()]
                    if exact_match:
                        return exact_match[0]
                    else:
                        print("Please be more specific.")
            else:
                print(f"❌ '{city}' not found. Try: {', '.join(self.available_cities[:5])}...")
    
    def get_date_input(self, prompt="date"):
        """Get date input with validation"""
        print(f"\n📅 Available date range: {self.date_range['min']} to {self.date_range['max']}")
        
        while True:
            date_str = input(f"👉 Enter {prompt} (YYYY-MM-DD): ").strip()
            if not date_str:
                return None
            
            try:
                date_obj = datetime.strptime(date_str, '%Y-%m-%d')
                min_date = datetime.strptime(self.date_range['min'], '%Y-%m-%d')
                max_date = datetime.strptime(self.date_range['max'], '%Y-%m-%d')
                
                if min_date <= date_obj <= max_date:
                    return date_str
                else:
                    print(f"❌ Date out of range. Use: {self.date_range['min']} to {self.date_range['max']}")
            except ValueError:
                print("❌ Invalid date format. Use YYYY-MM-DD (e.g., 2025-04-23)")
    
    def get_warehouse_input(self):
        """Get warehouse input with suggestions"""
        print(f"\n🏭 Available warehouses: {', '.join(map(str, self.available_warehouses))}")
        
        while True:
            try:
                warehouse_id = input("👉 Enter warehouse ID: ").strip()
                if not warehouse_id:
                    return None
                
                warehouse_id = int(warehouse_id)
                if warehouse_id in self.available_warehouses:
                    return warehouse_id
                else:
                    print(f"❌ Warehouse {warehouse_id} not found. Available: {', '.join(map(str, self.available_warehouses))}")
            except ValueError:
                print("❌ Please enter a valid warehouse ID number")
    
    def get_month_input(self):
        """Get month input"""
        print("\n📅 Enter month (01-12)")
        
        while True:
            month = input("👉 Enter month (MM): ").strip()
            if not month:
                return None
            
            if month in [f"{i:02d}" for i in range(1, 13)]:
                return month
            else:
                print("❌ Invalid month. Use 01-12 (e.g., 08 for August)")
    
    def get_number_input(self, prompt, min_val, max_val):
        """Get numeric input with validation"""
        while True:
            try:
                value = input(f"👉 Enter {prompt} ({min_val}-{max_val:,}): ").strip()
                if not value:
                    return None
                
                value = int(value)
                if min_val <= value <= max_val:
                    return value
                else:
                    print(f"❌ Value out of range. Use {min_val}-{max_val:,}")
            except ValueError:
                print(f"❌ Please enter a valid number")
    
    def run_client_analysis(self, client_id, period_days):
        """Run client-specific analysis"""
        print(f"\n=== CLIENT ANALYSIS: Client {client_id} - Last {period_days} Days ===")
        
        # Get recent orders for this client
        recent_date = datetime.now() - timedelta(days=period_days)
        client_orders = self.analyzer.orders[
            (self.analyzer.orders['client_id'] == client_id) &
            (self.analyzer.orders['order_date'] >= recent_date)
        ]
        
        failed_orders = client_orders[client_orders['status'].isin(['Failed', 'Returned'])]
        
        print(f"📊 CLIENT PERFORMANCE:")
        print(f"   • Total orders: {len(client_orders)}")
        print(f"   • Failed orders: {len(failed_orders)} ({len(failed_orders)/len(client_orders)*100:.1f}%)")
        
        if len(failed_orders) > 0:
            correlations = self.analyzer.correlate_failure_causes(failed_orders['order_id'].tolist()[:10])
            
            # Show failure patterns
            failure_patterns = Counter([c.get('failure_reason') for c in correlations if c.get('failure_reason')])
            print(f"\n🔍 FAILURE PATTERNS:")
            for reason, count in failure_patterns.most_common(3):
                print(f"   • {reason}: {count} orders")
    
    def run_festival_analysis(self, start_date, end_date):
        """Run festival period analysis"""
        print(f"\n=== FESTIVAL IMPACT ANALYSIS: {start_date} to {end_date} ===")
        
        # Get orders in festival period
        start_dt = pd.to_datetime(start_date)
        end_dt = pd.to_datetime(end_date)
        
        festival_orders = self.analyzer.orders[
            (self.analyzer.orders['order_date'] >= start_dt) &
            (self.analyzer.orders['order_date'] <= end_dt)
        ]
        
        failed_orders = festival_orders[festival_orders['status'].isin(['Failed', 'Returned'])]
        
        print(f"📊 FESTIVAL PERIOD PERFORMANCE:")
        print(f"   • Total orders: {len(festival_orders)}")
        print(f"   • Failed orders: {len(failed_orders)} ({len(failed_orders)/len(festival_orders)*100:.1f}%)")
        
        # Compare with normal period
        normal_orders = self.analyzer.orders[
            (self.analyzer.orders['order_date'] < start_dt) |
            (self.analyzer.orders['order_date'] > end_dt)
        ]
        normal_failed = normal_orders[normal_orders['status'].isin(['Failed', 'Returned'])]
        normal_failure_rate = len(normal_failed) / len(normal_orders) * 100 if len(normal_orders) > 0 else 0
        
        print(f"   • Normal failure rate: {normal_failure_rate:.1f}%")
        print(f"   • Festival impact: {(len(failed_orders)/len(festival_orders)*100) - normal_failure_rate:+.1f}% change")
    
    def run_comparative_analysis(self, city1, city2, period_days):
        """Run comparative city analysis"""
        print(f"\n=== COMPARATIVE ANALYSIS: {city1} vs {city2} - Last {period_days} Days ===")
        
        recent_date = datetime.now() - timedelta(days=period_days)
        
        for city in [city1, city2]:
            city_orders = self.analyzer.orders[
                (self.analyzer.orders['city'].str.contains(city, case=False, na=False)) &
                (self.analyzer.orders['order_date'] >= recent_date)
            ]
            
            failed_orders = city_orders[city_orders['status'].isin(['Failed', 'Returned'])]
            failure_rate = len(failed_orders) / len(city_orders) * 100 if len(city_orders) > 0 else 0
            
            print(f"\n📊 {city.upper()} PERFORMANCE:")
            print(f"   • Total orders: {len(city_orders)}")
            print(f"   • Failed orders: {len(failed_orders)} ({failure_rate:.1f}%)")
            
            if len(failed_orders) > 0:
                correlations = self.analyzer.correlate_failure_causes(failed_orders['order_id'].tolist()[:5])
                failure_patterns = Counter([c.get('failure_reason') for c in correlations if c.get('failure_reason')])
                print(f"   • Top failure reason: {failure_patterns.most_common(1)[0][0] if failure_patterns else 'Not available'}")
    
    def show_architecture(self):
        """Show system architecture"""
        print("\n🏗️ SYSTEM ARCHITECTURE")
        print("=" * 60)
        
        try:
            # Import and run the architecture diagram
            os.system('python architecture_diagram.py')
        except:
            print("Architecture diagram not available. Please run 'python architecture_diagram.py' separately.")
        
        input("\nPress Enter to continue...")
    
    def show_exit_message(self):
        """Show exit message"""
        print("\n🎯 Thank you for using DeliverSure Interactive AI System!")
        print("=" * 60)
        print("💡 Key Takeaways:")
        print("   ✅ AI-powered insights provide deeper business understanding")
        print("   ✅ Order-level details enable immediate operational action")
        print("   ✅ Interactive analysis makes complex data accessible")
        print("   ✅ Custom queries help explore specific business scenarios")
        print()
        print("📊 For detailed analysis reports, check the generated outputs above.")
        print("🤖 To enable full AI capabilities, configure OpenAI API keys in .env file.")
        print()
        print("Goodbye! 👋")

def main():
    """Main entry point"""
    interactive_system = InteractiveDeliverSure()
    interactive_system.run()

if __name__ == "__main__":
    main()