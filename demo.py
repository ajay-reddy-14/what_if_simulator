"""
Standalone Demo - Generate Complete Analysis Package
Run this to create a full analysis with all charts and Excel report
"""

import sys
import os
sys.path.append('src')

from monte_carlo_engine import MonteCarloSimulator, SimulationParameters, run_scenario_comparison
from visualizations import SimulationVisualizer
from excel_export import export_simulation_to_excel
import matplotlib
matplotlib.use('Agg')  # Non-interactive backend
import matplotlib.pyplot as plt


def main():
    print("\n" + "="*70)
    print("  MONTE CARLO FINANCIAL SIMULATOR - DEMO")
    print("="*70 + "\n")
    
    print("📊 Scenario: E-commerce company evaluating pricing strategy")
    print("   Base Revenue: $1,000,000")
    print("   COGS: 60%")
    print("   Operating Expenses: $250,000")
    print()
    
    # Create simulation parameters
    params = SimulationParameters(
        base_revenue=1_000_000,
        base_cogs_pct=0.60,
        base_opex=250_000,
        num_simulations=10_000,
        revenue_volatility=0.15,
        cogs_volatility=0.10,
        opex_volatility=0.08
    )
    
    print("🔄 Running Monte Carlo simulation (10,000 scenarios)...")
    simulator = MonteCarloSimulator(params)
    results = simulator.run_simulation()
    
    # Display key results
    print("\n✅ Simulation Complete!\n")
    
    stats = simulator.get_percentile_values('Net_Profit')
    print("📈 KEY RESULTS:")
    print(f"   Expected Profit (Mean): ${stats['Mean']:,.0f}")
    print(f"   Median Profit (P50): ${stats['P50_Median']:,.0f}")
    print(f"   Best Case (P90): ${stats['P90_Optimistic']:,.0f}")
    print(f"   Worst Case (P10): ${stats['P10_Pessimistic']:,.0f}")
    print(f"   Standard Deviation: ${stats['Std_Dev']:,.0f}")
    
    risk = simulator.calculate_risk_metrics()
    print(f"\n📊 RISK METRICS:")
    print(f"   Probability of Profit: {risk['Probability_Profitable']:.1f}%")
    print(f"   Probability of Loss: {risk['Probability_Loss']:.1f}%")
    print(f"   Value at Risk (10%): ${risk['Value_at_Risk_10pct']:,.0f}")
    
    # Generate visualizations
    print(f"\n🎨 Generating visualizations...")
    viz = SimulationVisualizer(results)
    
    os.makedirs('outputs', exist_ok=True)
    
    print("   1/5 Creating profit distribution chart...")
    fig1 = viz.plot_profit_distribution('outputs/profit_distribution.png')
    plt.close()
    
    print("   2/5 Creating percentile ranges chart...")
    fig2 = viz.plot_percentile_ranges('outputs/percentile_ranges.png')
    plt.close()
    
    print("   3/5 Creating risk zones visualization...")
    fig3 = viz.plot_risk_zones('outputs/risk_zones.png')
    plt.close()
    
    print("   4/5 Creating sensitivity analysis...")
    sensitivity = simulator.sensitivity_analysis()
    fig4 = viz.plot_tornado_chart(sensitivity, 'outputs/sensitivity_analysis.png')
    plt.close()
    
    print("   5/5 Creating executive dashboard...")
    fig5 = viz.create_summary_dashboard('outputs/executive_dashboard.png')
    plt.close()
    
    # Sensitivity analysis details
    print(f"\n🎯 SENSITIVITY ANALYSIS:")
    print(f"   Variables ranked by impact on profitability:")
    for _, row in sensitivity.iterrows():
        impact = "High" if row['Impact_Score'] > 0.5 else "Medium" if row['Impact_Score'] > 0.3 else "Low"
        direction = "↑" if row['Correlation'] > 0 else "↓"
        print(f"   {direction} {row['Variable']}: {row['Impact_Score']:.3f} ({impact} impact)")
    
    # Generate Excel report
    print(f"\n📄 Generating Excel report...")
    excel_file = export_simulation_to_excel(simulator, results, 'outputs/simulation_report.xlsx')
    
    # Scenario comparison
    print(f"\n🔄 Running scenario comparison...")
    
    # Scenario: What if we increase prices by 10%?
    price_increase = SimulationParameters(
        base_revenue=1_000_000,
        base_cogs_pct=0.60,
        base_opex=250_000,
        num_simulations=5_000,
        revenue_volatility=0.15,
        cogs_volatility=0.10,
        opex_volatility=0.08,
        revenue_growth=0.10  # 10% price increase
    )
    
    # Scenario: What if costs increase by 15%?
    cost_increase = SimulationParameters(
        base_revenue=1_000_000,
        base_cogs_pct=0.60,
        base_opex=250_000,
        num_simulations=5_000,
        revenue_volatility=0.15,
        cogs_volatility=0.10,
        opex_volatility=0.08,
        cogs_increase=0.15  # 15% cost increase
    )
    
    scenarios = [
        ("Base Case", params),
        ("+10% Price", price_increase),
        ("+15% Costs", cost_increase)
    ]
    
    comparison = run_scenario_comparison(scenarios)
    
    print(f"\n📊 SCENARIO COMPARISON:")
    print(comparison.to_string(index=False))
    
    # Visualization
    fig_comp = viz.plot_scenario_comparison(comparison, 'outputs/scenario_comparison.png')
    plt.close()
    
    # Save comparison to CSV
    comparison.to_csv('outputs/scenario_comparison.csv', index=False)
    
    # Summary statistics to CSV
    results.to_csv('outputs/full_results.csv', index=False)
    
    print(f"\n" + "="*70)
    print("✨ ANALYSIS COMPLETE!")
    print("="*70)
    print(f"\n📁 Generated Files:")
    print(f"   📊 Visualizations:")
    print(f"      • outputs/profit_distribution.png")
    print(f"      • outputs/percentile_ranges.png")
    print(f"      • outputs/risk_zones.png")
    print(f"      • outputs/sensitivity_analysis.png")
    print(f"      • outputs/executive_dashboard.png")
    print(f"      • outputs/scenario_comparison.png")
    print(f"   📄 Data Files:")
    print(f"      • outputs/simulation_report.xlsx (Interactive Excel)")
    print(f"      • outputs/full_results.csv (All 10,000 scenarios)")
    print(f"      • outputs/scenario_comparison.csv")
    
    print(f"\n💡 RECOMMENDATION:")
    if risk['Probability_Profitable'] > 80:
        print(f"   ✅ LOW RISK: Proceed with confidence")
        print(f"      {risk['Probability_Profitable']:.1f}% probability of profitability")
    elif risk['Probability_Profitable'] > 60:
        print(f"   ⚠️  MEDIUM RISK: Proceed with caution")
        print(f"      {risk['Probability_Profitable']:.1f}% probability of profitability")
        print(f"      Consider risk mitigation strategies")
    else:
        print(f"   ❌ HIGH RISK: Reconsider this opportunity")
        print(f"      Only {risk['Probability_Profitable']:.1f}% probability of profitability")
    
    print(f"\n🎯 Next Steps:")
    print(f"   1. Review visualizations in the outputs/ folder")
    print(f"   2. Open simulation_report.xlsx for interactive analysis")
    print(f"   3. Adjust parameters and re-run for different scenarios")
    print(f"   4. Use insights to inform business decisions")
    
    print(f"\n" + "="*70 + "\n")


if __name__ == "__main__":
    main()
