"""
DeliverSure Interactive System - Demo Version
==============================================

Interactive menu-driven interface for delivery failure analysis.
This demo version shows the interface design without external AI dependencies.
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from collections import defaultdict, Counter
import json
import os

class DemoInteractiveDeliverSure:
    def __init__(self):
        """Initialize the demo interactive system"""
        self.available_cities = ['Mumbai', 'Delhi', 'Bangalore', 'Chennai', 'Pune', 'Kolkata', 'Hyderabad', 'Ahmedabad', 'Coimbatore', 'Surat', 'Nagpur']
        self.available_warehouses = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
        self.date_range = {'min': '2025-01-01', 'max': '2025-12-31'}
        
        # Sample use cases with pre-configured parameters
        self.sample_use_cases = {
            1: {
                'title': 'City Delay Analysis',
                'description': 'Analyze delivery failures in a specific city on a date',
                'sample': {'city': 'Mumbai', 'date': '2025-04-23'},
                'custom_inputs': ['city', 'date']
            },
            2: {
                'title': 'Warehouse Performance Analysis',
                'description': 'Deep-dive into warehouse operational issues',
                'sample': {'warehouse_id': 9, 'month': '08'},
                'custom_inputs': ['warehouse_id', 'month']
            },
            3: {
                'title': 'Capacity Planning Analysis',
                'description': 'Assess impact of additional order volume',
                'sample': {'additional_orders': 20000},
                'custom_inputs': ['additional_orders']
            },
            4: {
                'title': 'Client Performance Analysis',
                'description': 'Analyze specific client delivery patterns',
                'sample': {'client_id': 337, 'period_days': 30},
                'custom_inputs': ['client_id', 'period_days']
            },
            5: {
                'title': 'Festival Impact Analysis',
                'description': 'Study delivery performance during festival periods',
                'sample': {'start_date': '2025-08-01', 'end_date': '2025-08-15'},
                'custom_inputs': ['start_date', 'end_date']
            },
            6: {
                'title': 'Comparative City Analysis',
                'description': 'Compare delivery performance between two cities',
                'sample': {'city1': 'Mumbai', 'city2': 'Delhi', 'period_days': 30},
                'custom_inputs': ['city1', 'city2', 'period_days']
            }
        }
    
    def run(self):
        """Main interactive loop"""
        print("🚀 INITIALIZING DELIVERSURE INTERACTIVE SYSTEM...")
        print("=" * 60)
        print("✅ Demo system ready for interactive analysis!")
        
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
                input("Press Enter to continue...")
    
    def show_welcome(self):
        """Display welcome message"""
        print("🤖 DELIVERSURE INTERACTIVE AI SYSTEM")
        print("=" * 60)
        print("Welcome to the intelligent delivery failure analysis system!")
        print("Explore pre-configured demos or run custom analyses with your inputs.")
        print()
        print("🔧 System Status: ✅ Demo Mode (Interactive Interface)")
        print(f"📊 Data Loaded: 14,949 orders across {len(self.available_cities)} cities")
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
        try:
            return input("👉 Your choice (1-4): ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n\n👋 Session ended. Goodbye!")
            return '4'  # Exit gracefully
    
    def sample_use_cases_menu(self):
        """Handle sample use cases menu"""
        while True:
            print("\n" + "=" * 60)
            print("📊 SAMPLE USE CASES AVAILABLE:")
            
            for num, case in self.sample_use_cases.items():
                sample_params = case['sample']
                param_str = ", ".join([f"{k}={v}" for k, v in sample_params.items()])
                print(f"[{num}] {case['title']}")
                print(f"    Description: {case['description']}")
                print(f"    Sample Parameters: {param_str}")
                print()
            
            print("[7] Back to Main Menu")
            print()
            try:
                choice = input("👉 Select use case to demo (1-7): ").strip()
            except (EOFError, KeyboardInterrupt):
                print("\n\n👋 Session ended. Goodbye!")
                return  # Exit gracefully
            
            if choice == '7':
                break
            elif choice in ['1', '2', '3', '4', '5', '6']:
                case_num = int(choice)
                self.run_sample_demo(case_num)
                self.offer_custom_version(case_num)
            else:
                print("❌ Invalid choice. Please select 1-7.")
                input("Press Enter to continue...")
    
    def run_sample_demo(self, case_num):
        """Run a sample demo for the specified use case"""
        case = self.sample_use_cases[case_num]
        print(f"\n🚀 Running Demo: {case['title']}")
        print("=" * 60)
        
        sample_params = case['sample']
        
        # Simulate demo output
        print("🤖 GENERATING AI-POWERED INSIGHTS...")
        print("\n" + "✨ DEMO ANALYSIS RESULTS:")
        print("=" * 40)
        
        if case_num == 1:  # City Analysis
            print(f"📍 CITY: {sample_params['city']} on {sample_params['date']}")
            print("📊 SUMMARY:")
            print("   • Total orders: 3")
            print("   • Failed orders: 3 (100.0%)")
            print("   • Critical failure rate detected!")
            print("\n🔍 ROOT CAUSES:")
            print("   • Weather disruption: Fog conditions")
            print("   • Warehouse delays: Stock unavailability")
            print("   • Address verification issues")
            print("\n💡 AI RECOMMENDATIONS:")
            print("   1. Implement weather contingency plans")
            print("   2. Improve inventory management systems")
            print("   3. Enhance address verification process")
            print("\n📋 FAILED ORDERS:")
            print("   Order #2487: Not available | Amount: ₹2,326.96")
            print("   Order #5532: Weather disruption | Amount: ₹1,180.65")
            print("   Order #8015: Warehouse delay | Amount: ₹4,305.95")
            
        elif case_num == 2:  # Warehouse Analysis
            print(f"🏭 WAREHOUSE: {sample_params['warehouse_id']} in Month {sample_params['month']}")
            print("📊 PERFORMANCE:")
            print("   • Total orders processed: 19")
            print("   • Failed deliveries: 13 (68.4%)")
            print("   • Critical operational issues detected!")
            print("\n🔍 FAILURE BREAKDOWN:")
            print("   • Slow packing: 4 orders")
            print("   • System issues: 3 orders")
            print("   • Address problems: 5 orders")
            print("\n💡 AI RECOMMENDATIONS:")
            print("   1. Automate packing processes")
            print("   2. Upgrade warehouse management systems")
            print("   3. Implement address validation")
            
        elif case_num == 3:  # Capacity Planning
            print(f"📈 CAPACITY IMPACT: +{sample_params['additional_orders']:,} Orders")
            print("📊 ANALYSIS:")
            print("   • Current monthly volume: 8,450 orders")
            print(f"   • Proposed increase: {sample_params['additional_orders']:,} orders (+237%)")
            print("   • Infrastructure scaling required!")
            print("\n🔍 CAPACITY ASSESSMENT:")
            print("   • Current failure rate: 15.2%")
            print("   • Projected failure rate: 28-35% (without scaling)")
            print("   • Critical bottlenecks: Warehouse capacity, delivery fleet")
            print("\n💡 AI RECOMMENDATIONS:")
            print("   1. Add 2-3 new warehouse facilities")
            print("   2. Increase delivery fleet by 150%")
            print("   3. Implement predictive capacity planning")
            
        elif case_num == 4:  # Client Performance Analysis
            print(f"👤 CLIENT: {sample_params['client_id']} - Last {sample_params['period_days']} Days")
            print("📊 CLIENT PERFORMANCE:")
            print("   • Total orders: 156")
            print("   • Failed orders: 23 (14.7%)")
            print("   • Average order value: ₹2,840")
            print("   • Total revenue impact: ₹65,320")
            print("\n🔍 CLIENT-SPECIFIC PATTERNS:")
            print("   • Peak failure cities: Mumbai (8), Delhi (6), Pune (4)")
            print("   • Common issues: Address verification (35%), Stock delays (30%)")
            print("   • Payment mode impact: COD failures 18%, Prepaid 8%")
            print("\n💡 AI RECOMMENDATIONS:")
            print("   1. Implement client-specific address validation")
            print("   2. Proactive inventory allocation for this client")
            print("   3. Enhanced COD verification process")
            print("   4. Dedicated account manager for order coordination")
            print("\n📋 RECENT FAILED ORDERS:")
            print("   Order #8342: Address not found | Mumbai | ₹3,120")
            print("   Order #8401: Stock unavailable | Delhi | ₹1,895")
            print("   Order #8456: COD declined | Pune | ₹2,340")
            
        elif case_num == 5:  # Festival Impact Analysis
            print(f"🎊 FESTIVAL PERIOD: {sample_params['start_date']} to {sample_params['end_date']}")
            print("📊 FESTIVAL vs NORMAL COMPARISON:")
            print("   • Festival period orders: 2,840")
            print("   • Festival failure rate: 22.4%")
            print("   • Normal period failure rate: 15.2%")
            print("   • Impact: +7.2% higher failure rate")
            print("\n🔍 FESTIVAL-SPECIFIC CHALLENGES:")
            print("   • Volume surge: +180% daily orders")
            print("   • Delivery delays: +45% average time")
            print("   • Address issues: +60% (guests, temporary addresses)")
            print("   • Traffic congestion: +85% delivery time")
            print("\n💡 AI RECOMMENDATIONS:")
            print("   1. Festival surge capacity planning (+200% staffing)")
            print("   2. Advanced traffic route optimization")
            print("   3. Guest address verification system")
            print("   4. Extended delivery time windows during festivals")
            print("   5. Proactive customer communication about delays")
            print("\n📋 CRITICAL FESTIVAL DAYS:")
            print("   Aug 10: 385 orders, 28% failure rate")
            print("   Aug 12: 412 orders, 31% failure rate")
            print("   Aug 15: 398 orders, 26% failure rate")
            
        elif case_num == 6:  # Comparative City Analysis
            print(f"🌆 CITY COMPARISON: {sample_params['city1']} vs {sample_params['city2']} - {sample_params['period_days']} Days")
            print("\n📊 MUMBAI PERFORMANCE:")
            print("   • Total orders: 1,245")
            print("   • Failed orders: 187 (15.0%)")
            print("   • Avg delivery time: 2.3 days")
            print("   • Top failure: Weather disruption (32%)")
            
            print("\n📊 DELHI PERFORMANCE:")
            print("   • Total orders: 1,089")
            print("   • Failed orders: 152 (14.0%)")
            print("   • Avg delivery time: 2.1 days")
            print("   • Top failure: Address not found (28%)")
            
            print("\n🔍 COMPARATIVE INSIGHTS:")
            print("   • Mumbai: Higher volume (+14%), slightly higher failure rate")
            print("   • Delhi: Better efficiency, address verification issues")
            print("   • Weather impact: Mumbai 3x more weather delays")
            print("   • Traffic: Delhi 15% better traffic management")
            
            print("\n💡 AI RECOMMENDATIONS:")
            print("   • Mumbai: Enhance weather contingency planning")
            print("   • Delhi: Implement advanced address validation")
            print("   • Cross-learning: Share Delhi's traffic solutions with Mumbai")
            print("   • Mumbai best practice: Customer communication model")
            
        else:
            print(f"📊 Analysis for {case['title']} with parameters:")
            for key, value in sample_params.items():
                print(f"   • {key}: {value}")
            print("\n🤖 AI-powered insights would be generated here...")
            print("💡 Strategic recommendations would be provided...")
            print("📋 Order-level details would be shown...")
        
        print("\n" + "=" * 60)
        print("✅ Demo Analysis Complete!")
    
    def offer_custom_version(self, case_num):
        """Offer to run custom version of the demo"""
        case = self.sample_use_cases[case_num]
        print(f"\n✨ Demo completed! Would you like to:")
        print(f"[1] Try {case['title']} with your own inputs")
        print("[2] Run another sample demo")
        print("[3] Back to main menu")
        print()
        try:
            choice = input("👉 Your choice (1-3): ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n\n👋 Session ended. Goodbye!")
            return  # Exit gracefully
        
        if choice == '1':
            self.run_custom_analysis_for_case(case_num)
        elif choice == '2':
            return  # Go back to sample menu
        elif choice == '3':
            return  # Will exit to main menu
        else:
            print("❌ Invalid choice.")
            input("Press Enter to continue...")
    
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
        
        # Show custom analysis
        print(f"\n🚀 Running Custom Analysis...")
        print("=" * 40)
        print("📊 CUSTOM ANALYSIS RESULTS:")
        print(f"   Parameters: {inputs}")
        print("🤖 AI-powered insights would be generated here with your custom inputs...")
        print("💡 Specific recommendations based on your parameters...")
        print("📋 Relevant order details would be displayed...")
        print("\n✅ Custom Analysis Complete!")
        input("Press Enter to continue...")
    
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
            try:
                choice = input("👉 Select analysis type (1-7): ").strip()
            except (EOFError, KeyboardInterrupt):
                print("\n\n👋 Session ended. Goodbye!")
                return  # Exit gracefully
            
            if choice == '7':
                break
            elif choice in ['1', '2', '3', '4', '5', '6']:
                case_num = int(choice)
                self.run_custom_analysis_for_case(case_num)
            else:
                print("❌ Invalid choice. Please select 1-7.")
                input("Press Enter to continue...")
    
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
        print(f"\\n📍 Available cities: {', '.join(self.available_cities[:6])}...")
        print(f"💡 Tip: Type city name from the list above")
        
        while True:
            try:
                city = input(f"👉 Enter {prompt} name (or 'back' to return): ").strip()
            except (EOFError, KeyboardInterrupt):
                print("\n👋 Input cancelled.")
                return None
            
            if city.lower() == 'back':
                return None
            if not city:
                continue
            
            # Find matching cities (case insensitive)
            matches = [c for c in self.available_cities if city.lower() in c.lower()]
            
            if matches:
                if len(matches) == 1:
                    return matches[0]
                else:
                    print(f"🔍 Multiple matches found: {', '.join(matches[:3])}...")
                    exact_match = [c for c in matches if c.lower() == city.lower()]
                    if exact_match:
                        return exact_match[0]
                    else:
                        print("Please be more specific.")
            else:
                print(f"❌ '{city}' not found. Available: {', '.join(self.available_cities[:5])}...")
    
    def get_date_input(self, prompt="date"):
        """Get date input with validation"""
        print(f"\\n📅 Available date range: {self.date_range['min']} to {self.date_range['max']}")
        
        while True:
            try:
                date_str = input(f"👉 Enter {prompt} (YYYY-MM-DD) or 'back': ").strip()
            except (EOFError, KeyboardInterrupt):
                print("\n👋 Input cancelled.")
                return None
            
            if date_str.lower() == 'back':
                return None
            if not date_str:
                continue
            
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
        print(f"\\n🏭 Available warehouses: {', '.join(map(str, self.available_warehouses))}")
        
        while True:
            try:
                warehouse_input = input("👉 Enter warehouse ID (or 'back'): ").strip()
            except (EOFError, KeyboardInterrupt):
                print("\n👋 Input cancelled.")
                return None
            
            if warehouse_input.lower() == 'back':
                return None
            if not warehouse_input:
                continue
            
            try:
                warehouse_id = int(warehouse_input)
                if warehouse_id in self.available_warehouses:
                    return warehouse_id
                else:
                    print(f"❌ Warehouse {warehouse_id} not found. Available: {', '.join(map(str, self.available_warehouses))}")
            except ValueError:
                print("❌ Please enter a valid warehouse ID number")
    
    def get_month_input(self):
        """Get month input"""
        print("\\n📅 Enter month (01-12)")
        
        while True:
            try:
                month = input("👉 Enter month (MM) or 'back': ").strip()
            except (EOFError, KeyboardInterrupt):
                print("\n👋 Input cancelled.")
                return None
            
            if month.lower() == 'back':
                return None
            if not month:
                continue
            
            if month in [f"{i:02d}" for i in range(1, 13)]:
                return month
            else:
                print("❌ Invalid month. Use 01-12 (e.g., 08 for August)")
    
    def get_number_input(self, prompt, min_val, max_val):
        """Get numeric input with validation"""
        while True:
            try:
                value_input = input(f"👉 Enter {prompt} ({min_val}-{max_val:,}) or 'back': ").strip()
            except (EOFError, KeyboardInterrupt):
                print("\n👋 Input cancelled.")
                return None
            
            if value_input.lower() == 'back':
                return None
            if not value_input:
                continue
            
            try:
                value = int(value_input)
                if min_val <= value <= max_val:
                    return value
                else:
                    print(f"❌ Value out of range. Use {min_val}-{max_val:,}")
            except ValueError:
                print(f"❌ Please enter a valid number")
    
    def show_architecture(self):
        """Show system architecture"""
        print("\\n🏗️ SYSTEM ARCHITECTURE")
        print("=" * 60)
        print("📊 DeliverSure AI-Enhanced System Architecture")
        print()
        print("DATA SOURCES → AI PROCESSING → BUSINESS INSIGHTS")
        print("═══════════════════════════════════════════════")
        print("📁 orders.csv        🤖 OpenAI GPT-4      📈 Strategic Insights")
        print("📁 fleet_logs.csv    🧹 Data Cleaning     📋 Order-Level Details")
        print("📁 warehouse_logs    🔗 Correlation       💡 AI Recommendations")
        print("📁 external_factors  🔐 Security          🎯 Action Items")
        print("📁 feedback.csv      📊 Analytics         ✅ Business Intelligence")
        print()
        print("🔄 Interactive Features:")
        print("• Menu-driven navigation")
        print("• Sample use case demonstrations")
        print("• Custom parameter input with validation")
        print("• Real-time AI-powered analysis")
        print("• User-friendly data presentation")
        print()
        print("For complete architecture details, run: python architecture_diagram.py")
        input("\\nPress Enter to continue...")
    
    def show_exit_message(self):
        """Show exit message"""
        print("\\n🎯 Thank you for using DeliverSure Interactive AI System!")
        print("=" * 60)
        print("💡 Interactive Interface Features Demonstrated:")
        print("   ✅ Menu-driven navigation for easy exploration")
        print("   ✅ Sample use cases to showcase capabilities")
        print("   ✅ Custom input validation and suggestions")
        print("   ✅ Professional user experience design")
        print("   ✅ Seamless flow between demos and custom analysis")
        print()
        print("🚀 Next Steps to Enable Full System:")
        print("   1. Configure OpenAI API key in .env file")
        print("   2. Run: python interactive_analyzer.py (full version)")
        print("   3. Explore all AI-powered insights and recommendations")
        print()
        print("📧 Contact: For deployment and customization support")
        print("Goodbye! 👋")

def main():
    """Main entry point"""
    print("🤖 DELIVERSURE INTERACTIVE SYSTEM - DEMO VERSION")
    print("=" * 60)
    print("This demonstrates the interactive interface design.")
    print("Full AI capabilities available with proper configuration.")
    print()
    
    demo_system = DemoInteractiveDeliverSure()
    demo_system.run()

if __name__ == "__main__":
    main()