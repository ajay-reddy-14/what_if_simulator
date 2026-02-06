"""
Example Use Cases for Monte Carlo Financial Simulator
Demonstrates practical business scenarios
"""

import sys
sys.path.append('src')

from monte_carlo_engine import MonteCarloSimulator, SimulationParameters, run_scenario_comparison
from visualizations import SimulationVisualizer
from excel_export import export_simulation_to_excel
import matplotlib.pyplot as plt


def example_1_pricing_strategy():
    """
    Use Case 1: Should we increase prices by 15%?
    E-commerce company evaluating pricing strategy
    """
    print("="*70)
    print("USE CASE 1: Pricing Strategy Decision")
    print("="*70)
    print("\nScenario: E-commerce company considering 15% price increase")
    print("Question: Will increased prices lead to higher profits despite potential volume loss?")
    print()
    
    # Current state
    current = SimulationParameters(
        base_revenue=2_500_000,
        base_cogs_pct=0.55,
        base_opex=600_000,
        revenue_volatility=0.12,
        cogs_volatility=0.08,
        opex_volatility=0.06,
        num_simulations=10_000
    )
    
    # Price increase scenario (15% price bump, assume 8% volume loss)
    price_increase = SimulationParameters(
        base_revenue=2_500_000,
        base_cogs_pct=0.55,
        base_opex=600_000,
        revenue_volatility=0.15,  # More uncertainty with price change
        cogs_volatility=0.08,
        opex_volatility=0.06,
        revenue_growth=0.15 * 0.92 - 1,  # 15% price, -8% volume
        num_simulations=10_000
    )
    
    # Compare scenarios
    scenarios = [
        ("Current Pricing", current),
        ("15% Price Increase", price_increase)
    ]
    
    comparison = run_scenario_comparison(scenarios)
    print("\n" + comparison.to_string(index=False))
    print()
    
    # Recommendation
    current_profit = comparison[comparison['Scenario'] == 'Current Pricing']['Expected_Profit'].values[0]
    new_profit = comparison[comparison['Scenario'] == '15% Price Increase']['Expected_Profit'].values[0]
    
    print(f"\n💡 RECOMMENDATION:")
    if new_profit > current_profit:
        increase = ((new_profit - current_profit) / current_profit) * 100
        print(f"   ✅ Implement price increase - Expected profit improvement of ${new_profit - current_profit:,.0f} ({increase:.1f}%)")
    else:
        print(f"   ❌ Maintain current pricing - Price increase scenario shows lower expected profit")
    
    print("\n" + "="*70 + "\n")


def example_2_supplier_negotiation():
    """
    Use Case 2: Impact of 10% shipping cost increase
    Manufacturing company facing supplier price hikes
    """
    print("="*70)
    print("USE CASE 2: Supplier Cost Negotiation")
    print("="*70)
    print("\nScenario: Supplier threatening 10% price increase on raw materials")
    print("Question: What's the impact on profitability? Should we find alternative suppliers?")
    print()
    
    # Base case
    base = SimulationParameters(
        base_revenue=5_000_000,
        base_cogs_pct=0.65,
        base_opex=800_000,
        revenue_volatility=0.10,
        cogs_volatility=0.12,
        opex_volatility=0.05,
        num_simulations=10_000
    )
    
    # 10% cost increase
    cost_increase = SimulationParameters(
        base_revenue=5_000_000,
        base_cogs_pct=0.65,
        base_opex=800_000,
        revenue_volatility=0.10,
        cogs_volatility=0.12,
        opex_volatility=0.05,
        cogs_increase=0.10,
        num_simulations=10_000
    )
    
    # Alternative: Pass some costs to customers
    hybrid = SimulationParameters(
        base_revenue=5_000_000,
        base_cogs_pct=0.65,
        base_opex=800_000,
        revenue_volatility=0.12,
        cogs_volatility=0.12,
        opex_volatility=0.05,
        revenue_growth=0.05,  # 5% price increase
        cogs_increase=0.10,   # 10% cost increase
        num_simulations=10_000
    )
    
    scenarios = [
        ("Current State", base),
        ("Absorb 10% Cost Increase", cost_increase),
        ("Pass 5% to Customers", hybrid)
    ]
    
    comparison = run_scenario_comparison(scenarios)
    print("\n" + comparison.to_string(index=False))
    print()
    
    print(f"\n💡 RECOMMENDATION:")
    print(f"   Best strategy: Negotiate with supplier while preparing to pass partial")
    print(f"   costs to customers. The hybrid approach maintains profitability while")
    print(f"   minimizing customer price sensitivity risk.")
    
    print("\n" + "="*70 + "\n")


def example_3_market_expansion():
    """
    Use Case 3: Should we expand to a new geographic market?
    Retail business considering international expansion
    """
    print("="*70)
    print("USE CASE 3: Market Expansion Decision")
    print("="*70)
    print("\nScenario: Retail company considering expansion to new country")
    print("Question: Is the expected ROI worth the risk and investment?")
    print()
    
    # Conservative approach - stay in current market
    stay_current = SimulationParameters(
        base_revenue=3_000_000,
        base_cogs_pct=0.60,
        base_opex=500_000,
        revenue_volatility=0.08,
        cogs_volatility=0.06,
        opex_volatility=0.05,
        revenue_growth=0.05,  # 5% organic growth
        num_simulations=10_000
    )
    
    # Aggressive expansion - higher revenue potential but more risk
    expand = SimulationParameters(
        base_revenue=3_000_000,
        base_cogs_pct=0.60,
        base_opex=500_000,
        revenue_volatility=0.25,  # Much higher uncertainty in new market
        cogs_volatility=0.15,     # More supply chain complexity
        opex_volatility=0.12,     # New overhead costs
        revenue_growth=0.40,      # 40% revenue potential
        opex_increase=0.30,       # 30% higher operating costs
        num_simulations=10_000
    )
    
    scenarios = [
        ("Stay in Current Market", stay_current),
        ("Expand Internationally", expand)
    ]
    
    comparison = run_scenario_comparison(scenarios)
    print("\n" + comparison.to_string(index=False))
    print()
    
    # Detailed analysis
    print(f"\n💡 ANALYSIS:")
    expand_sim = MonteCarloSimulator(expand)
    expand_results = expand_sim.run_simulation()
    risk_metrics = expand_sim.calculate_risk_metrics()
    
    print(f"   Expected Value: ${risk_metrics['Expected_Value']:,.0f}")
    print(f"   Probability of Success: {risk_metrics['Probability_Profitable']:.1f}%")
    print(f"   Worst Case (P10): ${expand_results['Net_Profit'].quantile(0.10):,.0f}")
    print(f"   Best Case (P90): ${expand_results['Net_Profit'].quantile(0.90):,.0f}")
    
    if risk_metrics['Probability_Profitable'] > 70:
        print(f"\n   ✅ RECOMMENDATION: Proceed with expansion - Strong risk-adjusted returns")
    else:
        print(f"\n   ⚠️ RECOMMENDATION: High risk - Consider pilot program or phased approach")
    
    print("\n" + "="*70 + "\n")


def example_4_investment_decision():
    """
    Use Case 4: Evaluate capital investment in automation
    Manufacturing company considering $1M equipment purchase
    """
    print("="*70)
    print("USE CASE 4: Capital Investment Evaluation")
    print("="*70)
    print("\nScenario: Investing $1M in automation equipment")
    print("Question: What's the probability of achieving ROI within 3 years?")
    print()
    
    # Without automation
    no_investment = SimulationParameters(
        base_revenue=8_000_000,
        base_cogs_pct=0.70,
        base_opex=1_200_000,
        revenue_volatility=0.10,
        cogs_volatility=0.08,
        opex_volatility=0.06,
        num_simulations=10_000
    )
    
    # With automation - higher upfront cost but lower ongoing COGS
    with_automation = SimulationParameters(
        base_revenue=8_000_000,
        base_cogs_pct=0.70,
        base_opex=1_200_000,
        revenue_volatility=0.10,
        cogs_volatility=0.08,
        opex_volatility=0.06,
        cogs_increase=-0.15,  # 15% reduction in production costs
        opex_increase=0.08,   # 8% increase in maintenance/operation
        num_simulations=10_000
    )
    
    scenarios = [
        ("Status Quo", no_investment),
        ("Automation Investment", with_automation)
    ]
    
    comparison = run_scenario_comparison(scenarios)
    print("\n" + comparison.to_string(index=False))
    
    # Calculate payback period
    annual_savings = (comparison[comparison['Scenario'] == 'Automation Investment']['Expected_Profit'].values[0] -
                     comparison[comparison['Scenario'] == 'Status Quo']['Expected_Profit'].values[0])
    
    investment_cost = 1_000_000
    payback_period = investment_cost / annual_savings if annual_savings > 0 else float('inf')
    
    print(f"\n💡 INVESTMENT ANALYSIS:")
    print(f"   Initial Investment: ${investment_cost:,.0f}")
    print(f"   Expected Annual Savings: ${annual_savings:,.0f}")
    print(f"   Estimated Payback Period: {payback_period:.1f} years")
    
    if payback_period < 3:
        print(f"\n   ✅ STRONG ROI: Payback within {payback_period:.1f} years - Recommend proceeding")
    elif payback_period < 5:
        print(f"\n   ⚠️ MODERATE ROI: Payback in {payback_period:.1f} years - Evaluate alternatives")
    else:
        print(f"\n   ❌ WEAK ROI: Payback period too long - Not recommended")
    
    print("\n" + "="*70 + "\n")


def generate_full_report_example():
    """
    Generate a complete analysis with visualizations
    """
    print("="*70)
    print("GENERATING COMPLETE ANALYSIS PACKAGE")
    print("="*70)
    print("\nCreating comprehensive report with all visualizations...")
    
    # Run simulation
    params = SimulationParameters(
        base_revenue=2_000_000,
        base_cogs_pct=0.58,
        base_opex=450_000,
        revenue_volatility=0.15,
        cogs_volatility=0.10,
        opex_volatility=0.08,
        num_simulations=10_000
    )
    
    simulator = MonteCarloSimulator(params)
    results = simulator.run_simulation()
    
    # Create visualizations
    viz = SimulationVisualizer(results)
    
    print("\n1. Creating profit distribution chart...")
    fig1 = viz.plot_profit_distribution('../outputs/profit_distribution.png')
    plt.close()
    
    print("2. Creating percentile ranges chart...")
    fig2 = viz.plot_percentile_ranges('../outputs/percentile_ranges.png')
    plt.close()
    
    print("3. Creating risk zones visualization...")
    fig3 = viz.plot_risk_zones('../outputs/risk_zones.png')
    plt.close()
    
    print("4. Creating sensitivity analysis...")
    sensitivity = simulator.sensitivity_analysis()
    fig4 = viz.plot_tornado_chart(sensitivity, '../outputs/sensitivity_analysis.png')
    plt.close()
    
    print("5. Creating comprehensive dashboard...")
    fig5 = viz.create_summary_dashboard('../outputs/executive_dashboard.png')
    plt.close()
    
    print("\n6. Exporting to Excel...")
    from excel_export import export_simulation_to_excel
    excel_file = export_simulation_to_excel(simulator, results, '../outputs/simulation_report.xlsx')
    
    print(f"\n✅ Complete analysis package generated!")
    print(f"   - 5 professional charts saved to ../outputs/")
    print(f"   - Interactive Excel workbook: {excel_file}")
    
    print("\n" + "="*70 + "\n")


def main():
    """Run all examples"""
    print("\n")
    print("🎯 MONTE CARLO FINANCIAL SIMULATOR - USE CASE DEMONSTRATIONS")
    print("\n")
    
    example_1_pricing_strategy()
    example_2_supplier_negotiation()
    example_3_market_expansion()
    example_4_investment_decision()
    generate_full_report_example()
    
    print("\n✨ All examples completed successfully!")
    print("📁 Check the ../outputs/ directory for generated files")


if __name__ == "__main__":
    main()
