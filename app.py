"""
Interactive Streamlit Dashboard for Monte Carlo Financial Simulator
Allows users to adjust parameters and see real-time what-if analysis
"""

import streamlit as st
import pandas as pd
import numpy as np
import sys
import os

# Add src directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from monte_carlo_engine import MonteCarloSimulator, SimulationParameters, run_scenario_comparison
from visualizations import SimulationVisualizer


def main():
    st.set_page_config(page_title="Financial What-If Simulator", layout="wide", 
                       page_icon="📊")
    
    # Custom CSS
    st.markdown("""
        <style>
        .main-header {
            font-size: 2.5rem;
            font-weight: bold;
            color: #2E86AB;
            text-align: center;
            padding: 1rem 0;
        }
        .sub-header {
            font-size: 1.2rem;
            color: #6C757D;
            text-align: center;
            margin-bottom: 2rem;
        }
        .metric-card {
            background-color: #f8f9fa;
            padding: 1rem;
            border-radius: 0.5rem;
            border-left: 4px solid #2E86AB;
        }
        .stAlert {
            margin-top: 1rem;
        }
        </style>
    """, unsafe_allow_html=True)
    
    # Header
    st.markdown('<p class="main-header">📊 Strategic What-If Financial Simulator</p>', 
                unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Monte Carlo Analysis for Data-Driven Decision Making</p>', 
                unsafe_allow_html=True)
    
    # Sidebar for inputs
    st.sidebar.header("⚙️ Simulation Parameters")
    
    st.sidebar.markdown("---")
    st.sidebar.subheader("Base Financial Assumptions")
    
    base_revenue = st.sidebar.number_input(
        "Annual Revenue ($)",
        min_value=100000,
        max_value=100000000,
        value=1000000,
        step=50000,
        help="Expected annual revenue"
    )
    
    base_cogs_pct = st.sidebar.slider(
        "Cost of Goods Sold (%)",
        min_value=20.0,
        max_value=90.0,
        value=60.0,
        step=1.0,
        help="COGS as percentage of revenue"
    ) / 100
    
    base_opex = st.sidebar.number_input(
        "Operating Expenses ($)",
        min_value=10000,
        max_value=10000000,
        value=250000,
        step=10000,
        help="Fixed and variable operating costs"
    )
    
    st.sidebar.markdown("---")
    st.sidebar.subheader("Uncertainty Levels")
    st.sidebar.info("These represent the volatility/uncertainty in each variable")
    
    revenue_volatility = st.sidebar.slider(
        "Revenue Uncertainty (%)",
        min_value=1.0,
        max_value=50.0,
        value=15.0,
        step=1.0,
        help="Standard deviation of revenue outcomes"
    ) / 100
    
    cogs_volatility = st.sidebar.slider(
        "COGS Uncertainty (%)",
        min_value=1.0,
        max_value=30.0,
        value=10.0,
        step=1.0,
        help="Standard deviation of COGS percentage"
    ) / 100
    
    opex_volatility = st.sidebar.slider(
        "OpEx Uncertainty (%)",
        min_value=1.0,
        max_value=30.0,
        value=8.0,
        step=1.0,
        help="Standard deviation of operating expenses"
    ) / 100
    
    st.sidebar.markdown("---")
    st.sidebar.subheader("💡 What-If Scenarios")
    st.sidebar.info("Test how changes affect outcomes")
    
    revenue_growth = st.sidebar.slider(
        "Revenue Change (%)",
        min_value=-50.0,
        max_value=100.0,
        value=0.0,
        step=5.0,
        help="What if revenue increases/decreases by X%?"
    ) / 100
    
    cogs_increase = st.sidebar.slider(
        "COGS Change (%)",
        min_value=-30.0,
        max_value=50.0,
        value=0.0,
        step=5.0,
        help="What if costs increase/decrease by X%?"
    ) / 100
    
    opex_increase = st.sidebar.slider(
        "OpEx Change (%)",
        min_value=-30.0,
        max_value=50.0,
        value=0.0,
        step=5.0,
        help="What if operating expenses change by X%?"
    ) / 100
    
    num_simulations = st.sidebar.selectbox(
        "Number of Simulations",
        options=[1000, 5000, 10000, 25000],
        index=2,
        help="More simulations = more accurate but slower"
    )
    
    # Run Simulation Button
    st.sidebar.markdown("---")
    run_button = st.sidebar.button("🚀 Run Simulation", type="primary", use_container_width=True)
    
    # Main content area
    if run_button or 'simulation_run' not in st.session_state:
        with st.spinner("Running Monte Carlo simulation..."):
            # Create parameters
            params = SimulationParameters(
                base_revenue=base_revenue,
                base_cogs_pct=base_cogs_pct,
                base_opex=base_opex,
                num_simulations=num_simulations,
                revenue_volatility=revenue_volatility,
                cogs_volatility=cogs_volatility,
                opex_volatility=opex_volatility,
                revenue_growth=revenue_growth,
                cogs_increase=cogs_increase,
                opex_increase=opex_increase
            )
            
            # Run simulation
            simulator = MonteCarloSimulator(params)
            results = simulator.run_simulation()
            stats = simulator.get_percentile_values('Net_Profit')
            risk_metrics = simulator.calculate_risk_metrics()
            sensitivity = simulator.sensitivity_analysis()
            
            # Store in session state
            st.session_state['simulation_run'] = True
            st.session_state['results'] = results
            st.session_state['stats'] = stats
            st.session_state['risk_metrics'] = risk_metrics
            st.session_state['sensitivity'] = sensitivity
            st.session_state['simulator'] = simulator
    
    if 'simulation_run' in st.session_state:
        results = st.session_state['results']
        stats = st.session_state['stats']
        risk_metrics = st.session_state['risk_metrics']
        sensitivity = st.session_state['sensitivity']
        simulator = st.session_state['simulator']
        
        # Key Metrics Row
        st.markdown("### 📈 Key Results")
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric(
                label="Expected Profit",
                value=f"${stats['Mean']:,.0f}",
                delta=f"${stats['Mean'] - (base_revenue * (1-base_cogs_pct) - base_opex) * 0.75:,.0f} vs base"
            )
        
        with col2:
            st.metric(
                label="Median Profit (P50)",
                value=f"${stats['P50_Median']:,.0f}",
                delta=None
            )
        
        with col3:
            prob_profit = risk_metrics['Probability_Profitable']
            st.metric(
                label="Probability of Profit",
                value=f"{prob_profit:.1f}%",
                delta="High" if prob_profit > 75 else "Medium" if prob_profit > 50 else "Low"
            )
        
        with col4:
            st.metric(
                label="Risk (Std Dev)",
                value=f"${stats['Std_Dev']:,.0f}",
                delta=None
            )
        
        st.markdown("---")
        
        # Tabs for different views
        tab1, tab2, tab3, tab4 = st.tabs(["📊 Distribution", "📉 Risk Analysis", 
                                           "🎯 Sensitivity", "📋 Detailed Results"])
        
        with tab1:
            st.markdown("### Profit Distribution")
            st.markdown("This shows the range of possible outcomes from 10,000 simulated scenarios")
            
            # Create visualizer
            viz = SimulationVisualizer(results)
            
            # Plot distribution
            import matplotlib.pyplot as plt
            fig = viz.plot_profit_distribution()
            st.pyplot(fig)
            plt.close()
            
            # Percentile ranges
            st.markdown("### Outcome Ranges")
            fig2 = viz.plot_percentile_ranges()
            st.pyplot(fig2)
            plt.close()
        
        with tab2:
            st.markdown("### Risk Assessment")
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("#### Risk Zones")
                fig3 = viz.plot_risk_zones()
                st.pyplot(fig3)
                plt.close()
            
            with col2:
                st.markdown("#### Risk Metrics")
                risk_df = pd.DataFrame({
                    'Metric': list(risk_metrics.keys()),
                    'Value': [f"{v:.1f}%" if 'Probability' in k else f"${v:,.0f}" 
                             for k, v in risk_metrics.items()]
                })
                st.dataframe(risk_df, use_container_width=True, hide_index=True)
                
                # Interpretation
                st.markdown("#### 💡 Interpretation")
                if risk_metrics['Probability_Profitable'] > 80:
                    st.success("✅ **Low Risk**: Very high probability of profitability")
                elif risk_metrics['Probability_Profitable'] > 60:
                    st.warning("⚠️ **Medium Risk**: Good chance of profit but some downside")
                else:
                    st.error("❌ **High Risk**: Significant probability of loss")
        
        with tab3:
            st.markdown("### Sensitivity Analysis")
            st.markdown("Which variables have the biggest impact on profitability?")
            
            fig4 = viz.plot_tornado_chart(sensitivity)
            st.pyplot(fig4)
            plt.close()
            
            st.markdown("#### Variable Impact Details")
            st.dataframe(sensitivity, use_container_width=True, hide_index=True)
            
            st.info("""
            **How to read this:**
            - Variables closer to 1.0 have stronger impact on profit
            - Positive correlation = when this increases, profit increases
            - Negative correlation = when this increases, profit decreases
            """)
        
        with tab4:
            st.markdown("### Detailed Statistics")
            
            # Full statistics table
            full_stats = simulator.calculate_statistics()
            st.dataframe(full_stats.style.format("${:,.2f}"), use_container_width=True)
            
            # Sample outcomes
            st.markdown("### Sample Scenarios (First 100)")
            st.dataframe(results.head(100).style.format("${:,.2f}"), 
                        use_container_width=True, height=400)
            
            # Download button
            csv = results.to_csv(index=False)
            st.download_button(
                label="📥 Download Full Results (CSV)",
                data=csv,
                file_name="monte_carlo_results.csv",
                mime="text/csv"
            )
        
        # Scenario Comparison Section
        st.markdown("---")
        st.markdown("### 🔄 Compare Scenarios")
        
        with st.expander("Run Multi-Scenario Comparison"):
            st.markdown("Compare your current scenario against alternative strategies")
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.markdown("**Optimistic Scenario**")
                opt_rev_growth = st.slider("Revenue Growth", -20.0, 50.0, 20.0, key="opt_rev") / 100
                opt_cost_change = st.slider("Cost Reduction", -30.0, 10.0, -10.0, key="opt_cost") / 100
            
            with col2:
                st.markdown("**Pessimistic Scenario**")
                pess_rev_growth = st.slider("Revenue Growth", -50.0, 20.0, -15.0, key="pess_rev") / 100
                pess_cost_change = st.slider("Cost Increase", -10.0, 40.0, 15.0, key="pess_cost") / 100
            
            with col3:
                st.markdown("**Conservative Scenario**")
                cons_rev_growth = st.slider("Revenue Growth", -20.0, 20.0, 5.0, key="cons_rev") / 100
                cons_cost_change = st.slider("Cost Change", -10.0, 10.0, 2.0, key="cons_cost") / 100
            
            if st.button("Compare All Scenarios"):
                scenarios = [
                    ("Current", params),
                    ("Optimistic", SimulationParameters(
                        base_revenue=base_revenue, base_cogs_pct=base_cogs_pct,
                        base_opex=base_opex, num_simulations=5000,
                        revenue_volatility=revenue_volatility, cogs_volatility=cogs_volatility,
                        opex_volatility=opex_volatility,
                        revenue_growth=opt_rev_growth, cogs_increase=opt_cost_change
                    )),
                    ("Pessimistic", SimulationParameters(
                        base_revenue=base_revenue, base_cogs_pct=base_cogs_pct,
                        base_opex=base_opex, num_simulations=5000,
                        revenue_volatility=revenue_volatility, cogs_volatility=cogs_volatility,
                        opex_volatility=opex_volatility,
                        revenue_growth=pess_rev_growth, cogs_increase=pess_cost_change
                    )),
                    ("Conservative", SimulationParameters(
                        base_revenue=base_revenue, base_cogs_pct=base_cogs_pct,
                        base_opex=base_opex, num_simulations=5000,
                        revenue_volatility=revenue_volatility, cogs_volatility=cogs_volatility,
                        opex_volatility=opex_volatility,
                        revenue_growth=cons_rev_growth, cogs_increase=cons_cost_change
                    ))
                ]
                
                with st.spinner("Running scenario comparison..."):
                    comparison_df = run_scenario_comparison(scenarios)
                    
                    # Display comparison
                    st.markdown("#### Scenario Comparison Results")
                    st.dataframe(comparison_df.style.format({
                        'Expected_Profit': '${:,.0f}',
                        'Median_Profit': '${:,.0f}',
                        'Best_Case_P90': '${:,.0f}',
                        'Worst_Case_P10': '${:,.0f}',
                        'Probability_Profitable_%': '{:.1f}%',
                        'Risk_StdDev': '${:,.0f}'
                    }), use_container_width=True, hide_index=True)
                    
                    # Visualization
                    viz_comp = SimulationVisualizer(results)
                    fig_comp = viz_comp.plot_scenario_comparison(comparison_df)
                    st.pyplot(fig_comp)
                    plt.close()
    
    else:
        # Welcome screen
        st.info("👈 Adjust the parameters in the sidebar and click 'Run Simulation' to get started!")
        
        st.markdown("""
        ### How to Use This Tool
        
        1. **Set Base Assumptions**: Enter your expected revenue, costs, and expenses
        2. **Configure Uncertainty**: Define how much variability exists in each input
        3. **Test What-If Scenarios**: Adjust parameters to see how changes affect outcomes
        4. **Run Simulation**: Click the button to generate 10,000 possible scenarios
        5. **Analyze Results**: Review distributions, probabilities, and risk metrics
        
        ### What This Tool Does
        
        This Monte Carlo simulator helps you make better decisions by:
        - **Showing the range** of possible outcomes, not just one "perfect" number
        - **Quantifying risk** with probability distributions
        - **Identifying key drivers** through sensitivity analysis
        - **Comparing scenarios** to evaluate strategic options
        
        ### Business Applications
        
        - 💼 **Pricing Strategy**: Should we raise prices by 10%?
        - 📦 **Supplier Negotiations**: What if shipping costs increase?
        - 🚀 **Market Expansion**: Is entering a new market worth the risk?
        - 💰 **Investment Decisions**: What's the expected ROI range?
        """)


if __name__ == "__main__":
    main()
