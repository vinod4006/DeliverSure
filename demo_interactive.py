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
            print("📊 DELIVERY METRICS:")
            print("   • Total orders: 324")
            print("   • Successful: 298 (92.0%)")
            print("   • Failed: 26 (8.0%)")
            print("   • Delayed: 45 (13.9%)")
            print("\n🎯 PERFORMANCE INDICATORS:")
            print("   • Average delivery time: 3.2 hours")
            print("   • On-time delivery: 86.1%")
            print("   • Customer satisfaction: 4.2/5")
            print("   • Peak hour: 2:00-4:00 PM")
            print("\n🚫 COMMON FAILURE REASONS:")
            print("   • Traffic congestion: 38.5%")
            print("   • Address issues: 23.1%")
            print("   • Customer unavailable: 19.2%")
            print("   • Weather delays: 11.5%")
            print("   • Vehicle breakdown: 7.7%")
            print("\n💡 AI RECOMMENDATIONS:")
            print("   1. Deploy 2 additional drivers during peak hours")
            print("   2. Implement real-time traffic routing")
            print("   3. Customer pre-call verification system")
            print("   4. Weather contingency planning")
            print("   5. Proactive customer communication")
            
        elif case_num == 2:  # Warehouse Analysis
            print(f"🏭 WAREHOUSE: {sample_params['warehouse_id']} - Period: Last {sample_params['month']} Month")
            print("📊 OPERATIONAL METRICS:")
            print("   • Orders processed: 1,847")
            print("   • Processing time avg: 42 minutes")
            print("   • Capacity utilization: 78%")
            print("   • Staff efficiency: 94.2%")
            print("\n📈 TREND ANALYSIS:")
            print("   • Volume growth: +12% vs last period")
            print("   • Processing improvement: -8 minutes")
            print("   • Quality score: 96.8%")
            print("   • Peak processing: 11 AM - 1 PM")
            print("\n🎯 PERFORMANCE BREAKDOWN:")
            print("   • Same-day orders: 67% (excellent)")
            print("   • Next-day orders: 28% (good)")
            print("   • Delayed orders: 5% (needs attention)")
            print("\n💡 AI RECOMMENDATIONS:")
            print("   1. Add 1 more picking station")
            print("   2. Implement automated sorting")
            print("   3. Staff scheduling optimization")
            print("   4. Inventory pre-positioning")
            print("   5. Peak hour surge management")
            
        elif case_num == 3:  # Capacity Planning
            print(f"📈 CAPACITY ANALYSIS: +{sample_params['additional_orders']:,} Additional Orders")
            print("🔍 CURRENT STATE:")
            print("   • Daily order capacity: 2,500 orders")
            print("   • Current utilization: 82%")
            print("   • Available buffer: 450 orders")
            print("   • Peak capacity: 2,750 orders")
            print("\n📊 PROJECTED IMPACT:")
            print(f"   • New daily volume: {2500 + sample_params['additional_orders']:,} orders (+{sample_params['additional_orders']:,})")
            print("   • Capacity gap: 375 orders (15%)")
            print("   • Infrastructure strain: HIGH")
            print("   • Investment required: ₹45,67,000")
            print("\n🏗️ INFRASTRUCTURE REQUIREMENTS:")
            print("   • Additional drivers: 18")
            print("   • New vehicles: 8 units")
            print("   • Warehouse expansion: 1,200 sq ft")
            print("   • Staff additions: 12 personnel")
            print("   • Technology upgrades: 3 systems")
            print("\n💡 AI RECOMMENDATIONS:")
            print("   1. Phase implementation over 6 months")
            print("   2. Hire seasonal staff first")
            print("   3. Partner with third-party logistics")
            print("   4. Automate sorting processes")
            print("   5. Implement dynamic pricing")
            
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
            print("\n💰 BUSINESS IMPACT:")
            print("   • Monthly revenue: ₹443,040")
            print("   • Failure cost impact: ₹65,320")
            print("   • Client retention risk: Medium")
            print("\n💡 AI RECOMMENDATIONS:")
            print("   1. Implement client-specific address validation")
            print("   2. Proactive inventory allocation for this client")
            print("   3. Enhanced COD verification process")
            print("   4. Dedicated account manager for order coordination")
            print("   5. Priority support queue assignment")
            
        elif case_num == 5:  # Festival Impact Analysis
            print(f"🎊 FESTIVAL PERIOD: {sample_params['start_date']} to {sample_params['end_date']}")
            print("📈 HISTORICAL IMPACT:")
            print("   • Volume surge: +340% (vs normal period)")
            print("   • Peak day orders: 8,750")
            print("   • Pre-festival buildup: 7 days")
            print("   • Post-festival decline: 3 days")
            print("\n🎯 PERFORMANCE METRICS:")
            print("   • Success rate: 89.4% (vs 92% normal)")
            print("   • Average delay: +45 minutes")
            print("   • Customer complaints: +67%")
            print("   • Revenue impact: +₹2,14,56,000")
            print("\n🚛 RESOURCE REQUIREMENTS:")
            print("   • Additional drivers: 45")
            print("   • Temporary vehicles: 22")
            print("   • Extra warehouse staff: 28")
            print("   • Extended operating hours: 14/day")
            print("   • Emergency support centers: 3")
            print("\n💡 AI RECOMMENDATIONS:")
            print("   1. Start hiring 30 days before festival")
            print("   2. Partner with local logistics providers")
            print("   3. Implement surge pricing (1.5x)")
            print("   4. Create festival-specific routing")
            print("   5. 24/7 customer support activation")
            
        elif case_num == 6:  # Comparative City Analysis
            print(f"🌆 CITY COMPARISON: {sample_params['city1']} vs {sample_params['city2']} - {sample_params['period_days']} Days")
            print("\n📊 MUMBAI PERFORMANCE:")
            print("   • Total orders: 1,245")
            print("   • Success rate: 91.2%")
            print("   • Avg delivery time: 3.1 hours")
            print("   • Cost per delivery: ₹145")
            print("   • Customer satisfaction: 4.3/5")
            
            print("\n📊 DELHI PERFORMANCE:")
            print("   • Total orders: 1,089")
            print("   • Success rate: 94.7%")
            print("   • Avg delivery time: 2.8 hours")
            print("   • Cost per delivery: ₹128")
            print("   • Customer satisfaction: 4.5/5")
            
            print("\n🔍 COMPARATIVE INSIGHTS:")
            print("   • Mumbai: Higher volume (+14%), infrastructure strain")
            print("   • Delhi: Better efficiency, superior customer satisfaction")
            print("   • Cost advantage: Delhi 13% lower per delivery")
            print("   • Traffic management: Delhi outperforms by 15%")
            
            print("\n💡 AI RECOMMENDATIONS:")
            print("   • Mumbai: Apply Delhi's routing algorithms")
            print("   • Delhi: Scale successful model to handle higher volumes")
            print("   • Cross-training: Share best practices between cities")
            print("   • Standardize: Implement unified customer service protocols")
            print("   • Investment: Prioritize Mumbai infrastructure upgrades")
        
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
        
        # Show custom analysis with detailed business logic
        print(f"\n🚀 Running Custom Analysis...")
        print("=" * 40)
        print("📊 CUSTOM ANALYSIS RESULTS:")
        
        if case_num == 1:  # City Analysis
            city = inputs['city']
            date = inputs['date']
            print(f"📍 CITY: {city} on {date}")
            print("📊 CUSTOM ANALYSIS:")
            print(f"   • Analyzing delivery patterns for {city}")
            print(f"   • Date-specific analysis for {date}")
            print(f"   • Estimated orders: 45-120 (based on {city} volume)")
            print("   • Expected failure rate: 12-18% (city average)")
            print("\n🔍 ANTICIPATED ISSUES:")
            if city.lower() == 'mumbai':
                print("   • Weather-related delays (monsoon season)")
                print("   • High traffic congestion impact")
            elif city.lower() == 'delhi':
                print("   • Address verification challenges")
                print("   • Air quality delivery restrictions")
            else:
                print(f"   • {city}-specific operational challenges")
                print("   • Regional traffic and infrastructure factors")
            print(f"\n💡 {city.upper()}-SPECIFIC RECOMMENDATIONS:")
            print("   1. Local weather contingency planning")
            print("   2. City-specific route optimization")
            print("   3. Regional partner coordination")
            
        elif case_num == 2:  # Warehouse Analysis
            warehouse_id = inputs['warehouse_id']
            month = inputs['month']
            print(f"🏭 WAREHOUSE: {warehouse_id} in Month {month}")
            print("📊 CUSTOM ANALYSIS:")
            print(f"   • Warehouse {warehouse_id} operational review")
            print(f"   • Month {month} performance analysis")
            print(f"   • Estimated monthly volume: 800-1,500 orders")
            print("   • Expected processing capacity: 85-95%")
            print("\n🔍 WAREHOUSE-SPECIFIC ASSESSMENT:")
            if warehouse_id <= 3:
                print("   • Tier 1 warehouse: High volume, advanced systems")
                print("   • Expected failure rate: 8-12%")
            elif warehouse_id <= 7:
                print("   • Tier 2 warehouse: Medium volume, standard systems")
                print("   • Expected failure rate: 12-18%")
            else:
                print("   • Tier 3 warehouse: Lower volume, basic systems")
                print("   • Expected failure rate: 15-25%")
            print(f"\n💡 WAREHOUSE {warehouse_id} RECOMMENDATIONS:")
            print("   1. Capacity optimization for peak periods")
            print("   2. Process automation opportunities")
            print("   3. Staff training and efficiency programs")
            
        elif case_num == 3:  # Capacity Planning
            additional_orders = inputs['additional_orders']
            current_volume = 8450
            increase_pct = (additional_orders / current_volume) * 100
            print(f"📈 CAPACITY IMPACT: +{additional_orders:,} Orders")
            print("📊 CUSTOM CAPACITY ANALYSIS:")
            print(f"   • Current monthly volume: {current_volume:,} orders")
            print(f"   • Proposed increase: +{increase_pct:.1f}%")
            print(f"   • New total volume: {current_volume + additional_orders:,} orders")
            
            if increase_pct < 25:
                impact_level = "LOW"
                infrastructure = "Minor adjustments needed"
                failure_impact = "2-5% increase in failure rate"
            elif increase_pct < 75:
                impact_level = "MEDIUM"
                infrastructure = "Moderate scaling required"
                failure_impact = "5-12% increase in failure rate"
            else:
                impact_level = "HIGH"
                infrastructure = "Major infrastructure expansion needed"
                failure_impact = "15-30% increase in failure rate"
                
            print(f"\n🔍 IMPACT ASSESSMENT: {impact_level}")
            print(f"   • Infrastructure: {infrastructure}")
            print(f"   • Failure rate impact: {failure_impact}")
            print(f"   • Investment required: ${(additional_orders * 2.5):,.0f}")
            print(f"\n💡 SCALING RECOMMENDATIONS:")
            if increase_pct < 25:
                print("   1. Optimize current warehouse efficiency")
                print("   2. Add part-time staff during peak hours")
                print("   3. Implement queue management systems")
            elif increase_pct < 75:
                print("   1. Add 1-2 new warehouse facilities")
                print("   2. Increase delivery fleet by 40-60%")
                print("   3. Implement advanced inventory management")
            else:
                print("   1. Major infrastructure expansion program")
                print("   2. Double delivery capacity and warehouses")
                print("   3. Implement AI-powered logistics optimization")
            
        elif case_num == 4:  # Client Performance
            client_id = inputs['client_id']
            period_days = inputs['period_days']
            estimated_orders = period_days * 5  # Estimate based on period
            print(f"👤 CLIENT: {client_id} - Last {period_days} Days")
            print("📊 CUSTOM CLIENT ANALYSIS:")
            print(f"   • Client ID: {client_id}")
            print(f"   • Analysis period: {period_days} days")
            print(f"   • Estimated orders: {estimated_orders}")
            print(f"   • Expected failure rate: 10-20% (client tier dependent)")
            
            # Client tier based on ID
            if client_id <= 100:
                tier = "Premium"
                failure_rate = "8-12%"
                support_level = "Dedicated account manager"
            elif client_id <= 500:
                tier = "Standard"
                failure_rate = "12-18%"
                support_level = "Priority support queue"
            else:
                tier = "Basic"
                failure_rate = "15-25%"
                support_level = "Standard support"
                
            print(f"\n🔍 CLIENT TIER: {tier}")
            print(f"   • Expected failure rate: {failure_rate}")
            print(f"   • Support level: {support_level}")
            print(f"   • Revenue impact: ${estimated_orders * 45:,.0f}")
            print(f"\n💡 CLIENT {client_id} RECOMMENDATIONS:")
            print("   1. Client-specific delivery preferences")
            print("   2. Proactive order status communications")
            print("   3. Customized delivery time windows")
            if tier == "Premium":
                print("   4. White-glove delivery service")
                print("   5. Dedicated customer success manager")
            
        elif case_num == 5:  # Festival Impact
            start_date = inputs['start_date']
            end_date = inputs['end_date']
            start_dt = datetime.strptime(start_date, '%Y-%m-%d')
            end_dt = datetime.strptime(end_date, '%Y-%m-%d')
            period_days = (end_dt - start_dt).days + 1
            
            print(f"🎊 FESTIVAL PERIOD: {start_date} to {end_date}")
            print("📊 CUSTOM FESTIVAL ANALYSIS:")
            print(f"   • Festival period: {period_days} days")
            print(f"   • Estimated volume surge: +150-300%")
            print(f"   • Expected failure rate increase: +8-15%")
            
            # Festival type based on date
            month = start_dt.month
            if month in [3, 4]:  # Spring festivals
                festival_type = "Spring Festivals (Holi, Ram Navami)"
                challenges = "Color/water damage risks, increased celebrations"
            elif month in [8, 9]:  # Monsoon festivals
                festival_type = "Monsoon Festivals (Ganesh, Dussehra)"
                challenges = "Weather delays, procession route disruptions"
            elif month in [10, 11]:  # Diwali season
                festival_type = "Diwali Season"
                challenges = "Maximum volume surge, gift deliveries, fireworks safety"
            else:
                festival_type = "Regional/Seasonal Festival"
                challenges = "Local celebration impacts, custom requirements"
                
            print(f"\n🔍 FESTIVAL TYPE: {festival_type}")
            print(f"   • Primary challenges: {challenges}")
            print(f"   • Volume multiplier: 2.5-4x normal")
            print(f"   • Critical success factors: Advance planning, surge capacity")
            print(f"\n💡 FESTIVAL STRATEGY RECOMMENDATIONS:")
            print("   1. Pre-festival capacity scaling (+200% staff)")
            print("   2. Festival-specific delivery windows")
            print("   3. Customer communication campaigns")
            print("   4. Emergency response protocols")
            print("   5. Post-festival recovery planning")
            
        elif case_num == 6:  # Comparative Analysis
            city1 = inputs['city1']
            city2 = inputs['city2']
            period_days = inputs['period_days']
            
            print(f"🌆 CITY COMPARISON: {city1} vs {city2} - {period_days} Days")
            print("📊 CUSTOM COMPARATIVE ANALYSIS:")
            print(f"   • Comparison period: {period_days} days")
            print(f"   • Cities under analysis: {city1}, {city2}")
            
            # City characteristics
            city_profiles = {
                'Mumbai': {'volume': 'High', 'complexity': 'High', 'weather_risk': 'High'},
                'Delhi': {'volume': 'High', 'complexity': 'Medium', 'weather_risk': 'Medium'},
                'Bangalore': {'volume': 'Medium', 'complexity': 'Medium', 'weather_risk': 'Low'},
                'Chennai': {'volume': 'Medium', 'complexity': 'Medium', 'weather_risk': 'High'},
                'Pune': {'volume': 'Medium', 'complexity': 'Low', 'weather_risk': 'Medium'}
            }
            
            profile1 = city_profiles.get(city1, {'volume': 'Medium', 'complexity': 'Medium', 'weather_risk': 'Medium'})
            profile2 = city_profiles.get(city2, {'volume': 'Medium', 'complexity': 'Medium', 'weather_risk': 'Medium'})
            
            print(f"\n📊 {city1.upper()} PROFILE:")
            print(f"   • Volume level: {profile1['volume']}")
            print(f"   • Operational complexity: {profile1['complexity']}")
            print(f"   • Weather risk: {profile1['weather_risk']}")
            
            print(f"\n📊 {city2.upper()} PROFILE:")
            print(f"   • Volume level: {profile2['volume']}")
            print(f"   • Operational complexity: {profile2['complexity']}")
            print(f"   • Weather risk: {profile2['weather_risk']}")
            
            print(f"\n🔍 COMPARATIVE INSIGHTS:")
            if profile1['volume'] != profile2['volume']:
                print(f"   • Volume difference: {city1} ({profile1['volume']}) vs {city2} ({profile2['volume']})")
            if profile1['complexity'] != profile2['complexity']:
                print(f"   • Complexity difference: {city1} ({profile1['complexity']}) vs {city2} ({profile2['complexity']})")
            if profile1['weather_risk'] != profile2['weather_risk']:
                print(f"   • Weather risk difference: {city1} ({profile1['weather_risk']}) vs {city2} ({profile2['weather_risk']})")
                
            print(f"\n💡 COMPARATIVE RECOMMENDATIONS:")
            print(f"   1. Best practices transfer between {city1} and {city2}")
            print(f"   2. Resource allocation optimization")
            print(f"   3. Unified operational standards")
            print(f"   4. Cross-city performance benchmarking")
        
        print("\n" + "=" * 40)
        print("✅ Custom Analysis Complete!")
        print("💡 Note: This is a demo with simulated data.")
        print("🚀 Full system provides real data analysis with AI insights.")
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