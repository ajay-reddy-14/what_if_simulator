"""
Monte Carlo Financial Simulator
Core simulation engine for strategic what-if analysis
"""

import numpy as np
import pandas as pd
from dataclasses import dataclass
from typing import Dict, List, Tuple
import warnings
warnings.filterwarnings('ignore')


@dataclass
class SimulationParameters:
    """Configuration for Monte Carlo simulation"""
    base_revenue: float = 1_000_000  # Annual revenue
    base_cogs_pct: float = 0.60  # Cost of goods sold as % of revenue
    base_opex: float = 250_000  # Operating expenses
    num_simulations: int = 10_000
    
    # Uncertainty ranges (as standard deviation %)
    revenue_volatility: float = 0.15  # 15% std dev
    cogs_volatility: float = 0.10
    opex_volatility: float = 0.08
    
    # Scenario adjustments
    revenue_growth: float = 0.0  # % change
    cogs_increase: float = 0.0  # % change
    opex_increase: float = 0.0  # % change


class MonteCarloSimulator:
    """
    Monte Carlo simulation engine for financial modeling
    Generates thousands of possible outcomes based on input uncertainties
    """
    
    def __init__(self, params: SimulationParameters):
        self.params = params
        self.results = None
        self.summary_stats = None
        
    def run_simulation(self) -> pd.DataFrame:
        """
        Execute Monte Carlo simulation
        Returns DataFrame with all simulation results
        """
        np.random.seed(42)  # For reproducibility
        
        # Apply scenario adjustments to base values
        adj_revenue = self.params.base_revenue * (1 + self.params.revenue_growth)
        adj_cogs_pct = self.params.base_cogs_pct * (1 + self.params.cogs_increase)
        adj_opex = self.params.base_opex * (1 + self.params.opex_increase)
        
        # Generate random variations using normal distribution
        revenue_samples = np.random.normal(
            loc=adj_revenue,
            scale=adj_revenue * self.params.revenue_volatility,
            size=self.params.num_simulations
        )
        
        cogs_pct_samples = np.random.normal(
            loc=adj_cogs_pct,
            scale=adj_cogs_pct * self.params.cogs_volatility,
            size=self.params.num_simulations
        )
        
        opex_samples = np.random.normal(
            loc=adj_opex,
            scale=adj_opex * self.params.opex_volatility,
            size=self.params.num_simulations
        )
        
        # Ensure COGS percentage stays within realistic bounds (0-1)
        cogs_pct_samples = np.clip(cogs_pct_samples, 0.3, 0.9)
        
        # Calculate financial metrics for each simulation
        cogs = revenue_samples * cogs_pct_samples
        gross_profit = revenue_samples - cogs
        ebitda = gross_profit - opex_samples
        net_profit = ebitda * 0.75  # Simplified: assuming 25% tax + other expenses
        
        profit_margin = (net_profit / revenue_samples) * 100
        
        # Create results DataFrame
        self.results = pd.DataFrame({
            'Revenue': revenue_samples,
            'COGS': cogs,
            'COGS_Pct': cogs_pct_samples * 100,
            'Gross_Profit': gross_profit,
            'OpEx': opex_samples,
            'EBITDA': ebitda,
            'Net_Profit': net_profit,
            'Profit_Margin': profit_margin
        })
        
        return self.results
    
    def calculate_statistics(self) -> pd.DataFrame:
        """Calculate summary statistics from simulation results"""
        if self.results is None:
            self.run_simulation()
        
        stats = self.results.describe(percentiles=[0.1, 0.25, 0.5, 0.75, 0.9])
        
        # Add additional metrics
        additional_stats = pd.DataFrame({
            'Revenue': [
                (self.results['Revenue'] < 0).mean() * 100,
                self.results['Revenue'].std()
            ],
            'Net_Profit': [
                (self.results['Net_Profit'] < 0).mean() * 100,
                self.results['Net_Profit'].std()
            ]
        }, index=['Probability_Negative_%', 'Std_Deviation'])
        
        self.summary_stats = pd.concat([stats, additional_stats])
        return self.summary_stats
    
    def get_percentile_values(self, metric: str = 'Net_Profit') -> Dict[str, float]:
        """Get key percentile values for a specific metric"""
        if self.results is None:
            self.run_simulation()
        
        return {
            'P10_Pessimistic': self.results[metric].quantile(0.10),
            'P25': self.results[metric].quantile(0.25),
            'P50_Median': self.results[metric].quantile(0.50),
            'P75': self.results[metric].quantile(0.75),
            'P90_Optimistic': self.results[metric].quantile(0.90),
            'Mean': self.results[metric].mean(),
            'Std_Dev': self.results[metric].std()
        }
    
    def calculate_risk_metrics(self) -> Dict[str, float]:
        """Calculate risk and probability metrics"""
        if self.results is None:
            self.run_simulation()
        
        return {
            'Probability_Profitable': (self.results['Net_Profit'] > 0).mean() * 100,
            'Probability_Loss': (self.results['Net_Profit'] < 0).mean() * 100,
            'Probability_High_Profit': (self.results['Net_Profit'] > self.results['Net_Profit'].quantile(0.75)).mean() * 100,
            'Value_at_Risk_10pct': self.results['Net_Profit'].quantile(0.10),
            'Expected_Value': self.results['Net_Profit'].mean(),
            'Downside_Deviation': self.results[self.results['Net_Profit'] < 0]['Net_Profit'].std() if (self.results['Net_Profit'] < 0).any() else 0
        }
    
    def sensitivity_analysis(self) -> pd.DataFrame:
        """
        Perform sensitivity analysis to identify which variables 
        have the biggest impact on outcomes
        """
        if self.results is None:
            self.run_simulation()
        
        # Calculate correlation between inputs and Net Profit
        correlations = {
            'Revenue': self.results['Revenue'].corr(self.results['Net_Profit']),
            'COGS_Pct': self.results['COGS_Pct'].corr(self.results['Net_Profit']),
            'OpEx': self.results['OpEx'].corr(self.results['Net_Profit'])
        }
        
        # Calculate impact (change in output for 1% change in input)
        impacts = pd.DataFrame({
            'Variable': list(correlations.keys()),
            'Correlation': list(correlations.values()),
            'Impact_Score': [abs(v) for v in correlations.values()]
        }).sort_values('Impact_Score', ascending=False)
        
        return impacts


def run_scenario_comparison(scenarios: List[Tuple[str, SimulationParameters]]) -> pd.DataFrame:
    """
    Compare multiple scenarios side-by-side
    
    Args:
        scenarios: List of (scenario_name, parameters) tuples
    
    Returns:
        DataFrame comparing key metrics across scenarios
    """
    results = []
    
    for scenario_name, params in scenarios:
        sim = MonteCarloSimulator(params)
        sim.run_simulation()
        stats = sim.get_percentile_values('Net_Profit')
        risk = sim.calculate_risk_metrics()
        
        results.append({
            'Scenario': scenario_name,
            'Expected_Profit': stats['Mean'],
            'Median_Profit': stats['P50_Median'],
            'Best_Case_P90': stats['P90_Optimistic'],
            'Worst_Case_P10': stats['P10_Pessimistic'],
            'Probability_Profitable_%': risk['Probability_Profitable'],
            'Risk_StdDev': stats['Std_Dev']
        })
    
    return pd.DataFrame(results)


if __name__ == "__main__":
    # Example usage
    print("=" * 60)
    print("Monte Carlo Financial Simulator - Test Run")
    print("=" * 60)
    
    # Base case
    params = SimulationParameters()
    simulator = MonteCarloSimulator(params)
    results = simulator.run_simulation()
    
    print("\nSimulation completed: {:,} scenarios generated".format(len(results)))
    print("\nKey Statistics for Net Profit:")
    percentiles = simulator.get_percentile_values('Net_Profit')
    for key, value in percentiles.items():
        print(f"  {key}: ${value:,.0f}")
    
    print("\nRisk Metrics:")
    risk = simulator.calculate_risk_metrics()
    for key, value in risk.items():
        if 'Probability' in key:
            print(f"  {key}: {value:.1f}%")
        else:
            print(f"  {key}: ${value:,.0f}")
    
    print("\nSensitivity Analysis:")
    sensitivity = simulator.sensitivity_analysis()
    print(sensitivity.to_string(index=False))
