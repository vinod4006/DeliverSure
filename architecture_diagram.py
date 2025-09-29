"""
Simple ASCII diagram generator for DeliverSure system architecture
"""

def generate_architecture_diagram():
    diagram = """
DeliverSure System Architecture
===============================

DATA SOURCES                PROCESSING ENGINE               OUTPUT
┌─────────────────┐         ┌─────────────────┐            ┌─────────────────┐
│   orders.csv    │         │                 │            │                 │
│  (14,949 rows)  │────────▶│  Data Loader    │            │ Human-Readable  │
└─────────────────┘         │                 │            │   Insights      │
                            └─────────────────┘            │                 │
┌─────────────────┐         ┌─────────────────┐            │ • Root Causes   │
│ fleet_logs.csv  │         │                 │            │ • Patterns      │
│  (10,002 rows)  │────────▶│ Event Correlator│───────────▶│ • Trends        │
└─────────────────┘         │                 │            │ • Recommendations│
                            └─────────────────┘            │                 │
┌─────────────────┐         ┌─────────────────┐            └─────────────────┘
│warehouse_logs.csv│        │                 │            
│  (10,002 rows)  │────────▶│ Pattern Analyzer│            
└─────────────────┘         │                 │            
                            └─────────────────┘            
┌─────────────────┐         ┌─────────────────┐            
│external_factors │         │                 │            
│  (10,002 rows)  │────────▶│ Insight Generator│            
└─────────────────┘         │                 │            
                            └─────────────────┘            
┌─────────────────┐                                        
│  feedback.csv   │                                        
│  (10,002 rows)  │────────────────────────────────────────┘
└─────────────────┘                                        

CORRELATION STRATEGY
====================

Primary: order_id links all data sources
    orders ◄─── order_id ───► fleet_logs
      │                        │
      │                        │
      └── order_id ──► warehouse_logs
      │                        │
      │                        │
      └── order_id ──► external_factors
      │                        │
      │                        │
      └── order_id ──► feedback

Secondary: Date/Time + Location matching
    timestamp + city/warehouse correlation

BUSINESS USE CASES
==================

1. City Delays      │ 2. Client Failures  │ 3. Warehouse Analysis
   "Why Mumbai?"    │    "Why Client X?"   │    "Why Warehouse B?"
                    │                      │
4. City Comparison  │ 5. Festival Impact   │ 6. Capacity Planning
   "A vs B cities"  │    "Festival prep"   │    "New client impact"

OUTPUT FORMAT
=============

📊 SUMMARY: Quantified metrics
🔍 ANALYSIS: Root cause breakdown  
🌍 FACTORS: External influences
💡 RECOMMENDATIONS: Actionable steps
"""
    return diagram

if __name__ == "__main__":
    print(generate_architecture_diagram())