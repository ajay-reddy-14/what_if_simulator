"""
Visualization module for Monte Carlo simulation results
Creates publication-ready charts for client presentations
"""

import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import pandas as pd
from typing import Optional, List, Tuple

# Set professional styling
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)
plt.rcParams['font.size'] = 10
plt.rcParams['axes.labelsize'] = 11
plt.rcParams['axes.titlesize'] = 13
plt.rcParams['xtick.labelsize'] = 9
plt.rcParams['ytick.labelsize'] = 9


class SimulationVisualizer:
    """Create professional visualizations for Monte Carlo results"""
    
    def __init__(self, results_df: pd.DataFrame):
        self.results = results_df
        self.colors = {
            'primary': '#2E86AB',
            'secondary': '#A23B72',
            'success': '#06A77D',
            'warning': '#F18F01',
            'danger': '#C73E1D',
            'neutral': '#6C757D'
        }
    
    def plot_profit_distribution(self, save_path: Optional[str] = None):
        """
        Plot probability distribution of Net Profit outcomes
        with key percentiles highlighted
        """
        fig, ax = plt.subplots(figsize=(12, 6))
        
        # Create histogram with KDE overlay
        n, bins, patches = ax.hist(self.results['Net_Profit'], bins=50, 
                                     density=True, alpha=0.7, 
                                     color=self.colors['primary'], 
                                     edgecolor='black', linewidth=0.5)
        
        # Add KDE line
        from scipy import stats
        kde = stats.gaussian_kde(self.results['Net_Profit'])
        x_range = np.linspace(self.results['Net_Profit'].min(), 
                             self.results['Net_Profit'].max(), 200)
        ax.plot(x_range, kde(x_range), 'r-', linewidth=2, label='Probability Density')
        
        # Add percentile lines
        p10 = self.results['Net_Profit'].quantile(0.10)
        p50 = self.results['Net_Profit'].quantile(0.50)
        p90 = self.results['Net_Profit'].quantile(0.90)
        
        ax.axvline(p10, color=self.colors['danger'], linestyle='--', 
                   linewidth=2, label=f'P10 (Pessimistic): ${p10:,.0f}')
        ax.axvline(p50, color=self.colors['neutral'], linestyle='-', 
                   linewidth=2, label=f'P50 (Median): ${p50:,.0f}')
        ax.axvline(p90, color=self.colors['success'], linestyle='--', 
                   linewidth=2, label=f'P90 (Optimistic): ${p90:,.0f}')
        
        # Formatting
        ax.set_xlabel('Net Profit ($)', fontweight='bold')
        ax.set_ylabel('Probability Density', fontweight='bold')
        ax.set_title('Distribution of Net Profit Outcomes\nMonte Carlo Simulation (10,000 scenarios)', 
                     fontweight='bold', pad=20)
        ax.legend(loc='upper right', framealpha=0.95)
        ax.grid(True, alpha=0.3)
        
        # Format x-axis as currency
        ax.xaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'${x/1000:.0f}K'))
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        
        return fig
    
    def plot_percentile_ranges(self, save_path: Optional[str] = None):
        """
        Create box plot showing outcome ranges with color-coded risk zones
        """
        fig, ax = plt.subplots(figsize=(10, 6))
        
        # Calculate percentiles
        metrics = ['Revenue', 'Gross_Profit', 'EBITDA', 'Net_Profit']
        percentiles_data = []
        
        for metric in metrics:
            percentiles_data.append({
                'Metric': metric.replace('_', ' '),
                'P10': self.results[metric].quantile(0.10),
                'P25': self.results[metric].quantile(0.25),
                'P50': self.results[metric].quantile(0.50),
                'P75': self.results[metric].quantile(0.75),
                'P90': self.results[metric].quantile(0.90)
            })
        
        df_percentiles = pd.DataFrame(percentiles_data)
        
        # Create horizontal box-style plot
        y_pos = np.arange(len(metrics))
        
        for idx, row in df_percentiles.iterrows():
            # P10-P90 range (outer box - light)
            ax.barh(y_pos[idx], row['P90'] - row['P10'], left=row['P10'], 
                   height=0.4, color=self.colors['primary'], alpha=0.3)
            
            # P25-P75 range (inner box - darker)
            ax.barh(y_pos[idx], row['P75'] - row['P25'], left=row['P25'], 
                   height=0.4, color=self.colors['primary'], alpha=0.6)
            
            # Median line
            ax.plot([row['P50'], row['P50']], [y_pos[idx]-0.2, y_pos[idx]+0.2], 
                   color='white', linewidth=3)
            ax.plot([row['P50'], row['P50']], [y_pos[idx]-0.2, y_pos[idx]+0.2], 
                   color=self.colors['secondary'], linewidth=2)
        
        ax.set_yticks(y_pos)
        ax.set_yticklabels(df_percentiles['Metric'])
        ax.set_xlabel('Value ($)', fontweight='bold')
        ax.set_title('Financial Metrics - Outcome Ranges\n(Darker box = 50% probability zone, Lighter = 80% zone)', 
                     fontweight='bold', pad=20)
        ax.grid(True, alpha=0.3, axis='x')
        ax.xaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'${x/1000:.0f}K'))
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        
        return fig
    
    def plot_tornado_chart(self, sensitivity_df: pd.DataFrame, save_path: Optional[str] = None):
        """
        Create tornado chart showing which variables have biggest impact
        """
        fig, ax = plt.subplots(figsize=(10, 6))
        
        # Sort by impact
        sensitivity_df = sensitivity_df.sort_values('Impact_Score', ascending=True)
        
        # Create horizontal bar chart
        colors = [self.colors['danger'] if corr < 0 else self.colors['success'] 
                 for corr in sensitivity_df['Correlation']]
        
        bars = ax.barh(sensitivity_df['Variable'], sensitivity_df['Impact_Score'], 
                      color=colors, alpha=0.7, edgecolor='black', linewidth=1)
        
        # Add value labels
        for idx, (bar, value) in enumerate(zip(bars, sensitivity_df['Impact_Score'])):
            ax.text(value + 0.01, bar.get_y() + bar.get_height()/2, 
                   f'{value:.3f}', va='center', fontweight='bold')
        
        ax.set_xlabel('Impact Score (Correlation Strength)', fontweight='bold')
        ax.set_title('Sensitivity Analysis - Key Drivers of Profitability\n(Red = Negative impact, Green = Positive impact)', 
                     fontweight='bold', pad=20)
        ax.grid(True, alpha=0.3, axis='x')
        ax.set_xlim(0, max(sensitivity_df['Impact_Score']) * 1.15)
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        
        return fig
    
    def plot_risk_zones(self, save_path: Optional[str] = None):
        """
        Create risk zone visualization showing probability of different outcomes
        """
        fig, ax = plt.subplots(figsize=(12, 6))
        
        # Define zones
        profit = self.results['Net_Profit']
        
        zones = [
            ('Severe Loss', profit < profit.quantile(0.10), self.colors['danger']),
            ('Moderate Loss', (profit >= profit.quantile(0.10)) & (profit < 0), self.colors['warning']),
            ('Low Profit', (profit >= 0) & (profit < profit.quantile(0.50)), '#FDB44B'),
            ('Good Profit', (profit >= profit.quantile(0.50)) & (profit < profit.quantile(0.75)), self.colors['primary']),
            ('Excellent Profit', profit >= profit.quantile(0.75), self.colors['success'])
        ]
        
        zone_probs = []
        zone_colors = []
        zone_labels = []
        
        for label, condition, color in zones:
            prob = condition.mean() * 100
            zone_probs.append(prob)
            zone_colors.append(color)
            zone_labels.append(f'{label}\n({prob:.1f}%)')
        
        # Create pie chart
        wedges, texts, autotexts = ax.pie(zone_probs, labels=zone_labels, colors=zone_colors,
                                            autopct='', startangle=90, 
                                            wedgeprops=dict(width=0.5, edgecolor='white', linewidth=2))
        
        # Make text bold
        for text in texts:
            text.set_fontweight('bold')
            text.set_fontsize(11)
        
        ax.set_title('Probability of Outcome Zones\nBased on 10,000 Simulations', 
                     fontweight='bold', pad=20, fontsize=14)
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        
        return fig
    
    def plot_scenario_comparison(self, scenarios_df: pd.DataFrame, save_path: Optional[str] = None):
        """
        Compare multiple scenarios side-by-side
        """
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
        
        # Plot 1: Expected vs Best/Worst case
        x = np.arange(len(scenarios_df))
        width = 0.25
        
        ax1.bar(x - width, scenarios_df['Worst_Case_P10']/1000, width, 
               label='Worst Case (P10)', color=self.colors['danger'], alpha=0.7)
        ax1.bar(x, scenarios_df['Expected_Profit']/1000, width, 
               label='Expected Value', color=self.colors['primary'], alpha=0.7)
        ax1.bar(x + width, scenarios_df['Best_Case_P90']/1000, width, 
               label='Best Case (P90)', color=self.colors['success'], alpha=0.7)
        
        ax1.set_xlabel('Scenario', fontweight='bold')
        ax1.set_ylabel('Net Profit ($K)', fontweight='bold')
        ax1.set_title('Profit Outcomes by Scenario', fontweight='bold')
        ax1.set_xticks(x)
        ax1.set_xticklabels(scenarios_df['Scenario'], rotation=15, ha='right')
        ax1.legend()
        ax1.grid(True, alpha=0.3, axis='y')
        ax1.axhline(y=0, color='black', linestyle='-', linewidth=0.8)
        
        # Plot 2: Probability of success
        colors_prob = [self.colors['success'] if p > 75 else 
                      self.colors['warning'] if p > 50 else 
                      self.colors['danger'] for p in scenarios_df['Probability_Profitable_%']]
        
        bars = ax2.bar(scenarios_df['Scenario'], scenarios_df['Probability_Profitable_%'],
                      color=colors_prob, alpha=0.7, edgecolor='black', linewidth=1)
        
        # Add value labels
        for bar in bars:
            height = bar.get_height()
            ax2.text(bar.get_x() + bar.get_width()/2., height + 1,
                    f'{height:.1f}%', ha='center', va='bottom', fontweight='bold')
        
        ax2.set_xlabel('Scenario', fontweight='bold')
        ax2.set_ylabel('Probability (%)', fontweight='bold')
        ax2.set_title('Probability of Profitability', fontweight='bold')
        ax2.set_xticklabels(scenarios_df['Scenario'], rotation=15, ha='right')
        ax2.axhline(y=75, color='green', linestyle='--', linewidth=1, alpha=0.5, label='75% threshold')
        ax2.axhline(y=50, color='orange', linestyle='--', linewidth=1, alpha=0.5, label='50% threshold')
        ax2.set_ylim(0, 110)
        ax2.grid(True, alpha=0.3, axis='y')
        ax2.legend()
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        
        return fig
    
    def create_summary_dashboard(self, save_path: Optional[str] = None):
        """
        Create a comprehensive dashboard with all key visualizations
        """
        fig = plt.figure(figsize=(16, 10))
        gs = fig.add_gridspec(3, 2, hspace=0.3, wspace=0.3)
        
        # 1. Distribution
        ax1 = fig.add_subplot(gs[0, :])
        n, bins, patches = ax1.hist(self.results['Net_Profit'], bins=50, 
                                      density=True, alpha=0.7, 
                                      color=self.colors['primary'])
        p10 = self.results['Net_Profit'].quantile(0.10)
        p50 = self.results['Net_Profit'].quantile(0.50)
        p90 = self.results['Net_Profit'].quantile(0.90)
        ax1.axvline(p10, color='red', linestyle='--', linewidth=2, label=f'P10: ${p10:,.0f}')
        ax1.axvline(p50, color='gray', linestyle='-', linewidth=2, label=f'P50: ${p50:,.0f}')
        ax1.axvline(p90, color='green', linestyle='--', linewidth=2, label=f'P90: ${p90:,.0f}')
        ax1.set_title('Profit Distribution', fontweight='bold')
        ax1.legend()
        ax1.grid(True, alpha=0.3)
        
        # 2. Key metrics table
        ax2 = fig.add_subplot(gs[1, 0])
        ax2.axis('tight')
        ax2.axis('off')
        
        table_data = [
            ['Metric', 'Value'],
            ['Expected Profit', f"${self.results['Net_Profit'].mean():,.0f}"],
            ['Median Profit', f"${self.results['Net_Profit'].median():,.0f}"],
            ['Std Deviation', f"${self.results['Net_Profit'].std():,.0f}"],
            ['Prob. Profitable', f"{(self.results['Net_Profit'] > 0).mean()*100:.1f}%"],
            ['Min Outcome', f"${self.results['Net_Profit'].min():,.0f}"],
            ['Max Outcome', f"${self.results['Net_Profit'].max():,.0f}"]
        ]
        
        table = ax2.table(cellText=table_data, cellLoc='left', loc='center',
                         colWidths=[0.6, 0.4])
        table.auto_set_font_size(False)
        table.set_fontsize(10)
        table.scale(1, 2)
        
        # Style header row
        for i in range(2):
            table[(0, i)].set_facecolor(self.colors['primary'])
            table[(0, i)].set_text_props(weight='bold', color='white')
        
        ax2.set_title('Key Statistics', fontweight='bold')
        
        # 3. Revenue vs Profit scatter
        ax3 = fig.add_subplot(gs[1, 1])
        scatter = ax3.scatter(self.results['Revenue']/1000, 
                             self.results['Net_Profit']/1000,
                             c=self.results['Profit_Margin'], 
                             cmap='RdYlGn', alpha=0.5, s=10)
        ax3.set_xlabel('Revenue ($K)')
        ax3.set_ylabel('Net Profit ($K)')
        ax3.set_title('Revenue vs Profit', fontweight='bold')
        ax3.grid(True, alpha=0.3)
        plt.colorbar(scatter, ax=ax3, label='Margin %')
        
        # 4. Cumulative probability
        ax4 = fig.add_subplot(gs[2, :])
        sorted_profit = np.sort(self.results['Net_Profit'])
        cumulative = np.arange(1, len(sorted_profit) + 1) / len(sorted_profit) * 100
        ax4.plot(sorted_profit/1000, cumulative, linewidth=2, color=self.colors['primary'])
        ax4.axhline(y=50, color='gray', linestyle='--', alpha=0.5)
        ax4.axvline(x=0, color='red', linestyle='--', alpha=0.5)
        ax4.set_xlabel('Net Profit ($K)')
        ax4.set_ylabel('Cumulative Probability (%)')
        ax4.set_title('Cumulative Distribution Function', fontweight='bold')
        ax4.grid(True, alpha=0.3)
        ax4.fill_between(sorted_profit/1000, 0, cumulative, 
                        where=(sorted_profit < 0), alpha=0.3, color='red', label='Loss Zone')
        ax4.fill_between(sorted_profit/1000, 0, cumulative, 
                        where=(sorted_profit >= 0), alpha=0.3, color='green', label='Profit Zone')
        ax4.legend()
        
        fig.suptitle('Monte Carlo Simulation - Executive Dashboard', 
                    fontsize=16, fontweight='bold', y=0.995)
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        
        return fig


if __name__ == "__main__":
    # Test visualizations with sample data
    print("Visualization module loaded successfully")
