"""
Excel Export Module
Creates interactive Excel workbooks with simulation results
"""

import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.chart import LineChart, BarChart, Reference, ScatterChart, Series
from openpyxl.utils.dataframe import dataframe_to_rows
import numpy as np


class ExcelExporter:
    """Export Monte Carlo results to formatted Excel workbook"""
    
    def __init__(self, simulator, results_df):
        self.simulator = simulator
        self.results = results_df
        self.wb = Workbook()
        
        # Styling
        self.header_fill = PatternFill(start_color="2E86AB", end_color="2E86AB", fill_type="solid")
        self.header_font = Font(color="FFFFFF", bold=True, size=12)
        self.title_font = Font(bold=True, size=14)
        self.border = Border(
            left=Side(style='thin'),
            right=Side(style='thin'),
            top=Side(style='thin'),
            bottom=Side(style='thin')
        )
    
    def create_summary_sheet(self):
        """Create executive summary sheet"""
        ws = self.wb.active
        ws.title = "Executive Summary"
        
        # Title
        ws['A1'] = "Monte Carlo Financial Simulation - Executive Summary"
        ws['A1'].font = Font(bold=True, size=16)
        ws.merge_cells('A1:E1')
        
        # Key metrics
        ws['A3'] = "Key Performance Metrics"
        ws['A3'].font = self.title_font
        
        stats = self.simulator.get_percentile_values('Net_Profit')
        risk = self.simulator.calculate_risk_metrics()
        
        metrics_data = [
            ['Metric', 'Value', 'Description'],
            ['Expected Profit', f"${stats['Mean']:,.0f}", 'Average of all scenarios'],
            ['Median Profit (P50)', f"${stats['P50_Median']:,.0f}", '50th percentile outcome'],
            ['Best Case (P90)', f"${stats['P90_Optimistic']:,.0f}", '90th percentile - optimistic'],
            ['Worst Case (P10)', f"${stats['P10_Pessimistic']:,.0f}", '10th percentile - pessimistic'],
            ['Standard Deviation', f"${stats['Std_Dev']:,.0f}", 'Measure of risk/volatility'],
            ['', '', ''],
            ['Risk Metrics', '', ''],
            ['Probability of Profit', f"{risk['Probability_Profitable']:.1f}%", 'Chance of positive outcome'],
            ['Probability of Loss', f"{risk['Probability_Loss']:.1f}%", 'Chance of negative outcome'],
            ['Value at Risk (10%)', f"${risk['Value_at_Risk_10pct']:,.0f}", 'Worst expected outcome at 90% confidence']
        ]
        
        for row_idx, row_data in enumerate(metrics_data, start=4):
            for col_idx, value in enumerate(row_data, start=1):
                cell = ws.cell(row=row_idx, column=col_idx, value=value)
                if row_idx == 4 or row_idx == 11:  # Headers
                    cell.fill = self.header_fill
                    cell.font = self.header_font
                cell.border = self.border
        
        # Adjust column widths
        ws.column_dimensions['A'].width = 30
        ws.column_dimensions['B'].width = 20
        ws.column_dimensions['C'].width = 40
        
        # Recommendation section
        ws['A17'] = "Recommendation"
        ws['A17'].font = self.title_font
        
        recommendation = self._generate_recommendation(risk['Probability_Profitable'])
        ws['A18'] = recommendation
        ws['A18'].alignment = Alignment(wrap_text=True)
        ws.merge_cells('A18:E20')
        
        return ws
    
    def create_detailed_results_sheet(self):
        """Create sheet with full simulation results"""
        ws = self.wb.create_sheet("Detailed Results")
        
        # Title
        ws['A1'] = "Full Simulation Results"
        ws['A1'].font = self.title_font
        
        # Add dataframe
        for r_idx, row in enumerate(dataframe_to_rows(self.results, index=False, header=True), start=3):
            for c_idx, value in enumerate(row, start=1):
                cell = ws.cell(row=r_idx, column=c_idx, value=value)
                if r_idx == 3:  # Header row
                    cell.fill = self.header_fill
                    cell.font = self.header_font
                cell.border = self.border
                
                # Format as currency
                if c_idx > 1 and r_idx > 3:
                    cell.number_format = '$#,##0'
        
        # Adjust column widths
        for col in ws.columns:
            max_length = 0
            column = col[0].column_letter
            for cell in col:
                try:
                    if len(str(cell.value)) > max_length:
                        max_length = len(str(cell.value))
                except:
                    pass
            adjusted_width = min(max_length + 2, 20)
            ws.column_dimensions[column].width = adjusted_width
        
        return ws
    
    def create_statistics_sheet(self):
        """Create sheet with statistical summary"""
        ws = self.wb.create_sheet("Statistics")
        
        ws['A1'] = "Statistical Summary"
        ws['A1'].font = self.title_font
        
        # Get statistics
        stats_df = self.simulator.calculate_statistics()
        
        # Add to sheet
        for r_idx, row in enumerate(dataframe_to_rows(stats_df, index=True, header=True), start=3):
            for c_idx, value in enumerate(row, start=1):
                cell = ws.cell(row=r_idx, column=c_idx, value=value)
                if r_idx == 3:  # Header row
                    cell.fill = self.header_fill
                    cell.font = self.header_font
                cell.border = self.border
                
                # Format numbers
                if c_idx > 1 and r_idx > 3 and isinstance(value, (int, float)):
                    cell.number_format = '$#,##0.00'
        
        # Adjust widths
        for col_idx in range(1, ws.max_column + 1):
            ws.column_dimensions[chr(64 + col_idx)].width = 15
        
        return ws
    
    def create_charts_sheet(self):
        """Create sheet with charts"""
        ws = self.wb.create_sheet("Charts & Visualizations")
        
        ws['A1'] = "Visual Analysis"
        ws['A1'].font = self.title_font
        
        # Create histogram data for chart
        profit_data = self.results['Net_Profit'].values
        hist, bin_edges = np.histogram(profit_data, bins=30)
        
        # Add histogram data to sheet
        ws['G3'] = "Profit Range"
        ws['H3'] = "Frequency"
        ws['G3'].font = self.header_font
        ws['H3'].font = self.header_font
        
        for i, (freq, edge) in enumerate(zip(hist, bin_edges[:-1]), start=4):
            ws.cell(row=i, column=7, value=f"${edge:,.0f}")
            ws.cell(row=i, column=8, value=freq)
        
        # Create bar chart
        chart = BarChart()
        chart.title = "Profit Distribution"
        chart.x_axis.title = "Profit Range"
        chart.y_axis.title = "Frequency"
        
        data = Reference(ws, min_col=8, min_row=3, max_row=3 + len(hist))
        cats = Reference(ws, min_col=7, min_row=4, max_row=3 + len(hist))
        
        chart.add_data(data, titles_from_data=True)
        chart.set_categories(cats)
        chart.height = 10
        chart.width = 20
        
        ws.add_chart(chart, "A3")
        
        return ws
    
    def create_scenario_input_sheet(self):
        """Create interactive scenario input sheet"""
        ws = self.wb.create_sheet("What-If Scenarios")
        
        ws['A1'] = "Interactive What-If Analysis"
        ws['A1'].font = self.title_font
        
        # Instructions
        ws['A3'] = "Adjust the values below to see how different scenarios affect outcomes:"
        ws.merge_cells('A3:D3')
        
        # Input section
        ws['A5'] = "Input Parameters"
        ws['A5'].font = self.header_font
        ws['A5'].fill = self.header_fill
        
        params = self.simulator.params
        
        inputs = [
            ['Parameter', 'Current Value', 'Scenario 1', 'Scenario 2'],
            ['Base Revenue', params.base_revenue, '', ''],
            ['COGS %', params.base_cogs_pct * 100, '', ''],
            ['Operating Expenses', params.base_opex, '', ''],
            ['Revenue Growth %', params.revenue_growth * 100, '', ''],
            ['COGS Increase %', params.cogs_increase * 100, '', ''],
            ['OpEx Increase %', params.opex_increase * 100, '', '']
        ]
        
        for r_idx, row_data in enumerate(inputs, start=6):
            for c_idx, value in enumerate(row_data, start=1):
                cell = ws.cell(row=r_idx, column=c_idx, value=value)
                if r_idx == 6:
                    cell.fill = self.header_fill
                    cell.font = self.header_font
                cell.border = self.border
        
        ws.column_dimensions['A'].width = 25
        ws.column_dimensions['B'].width = 15
        ws.column_dimensions['C'].width = 15
        ws.column_dimensions['D'].width = 15
        
        return ws
    
    def _generate_recommendation(self, prob_profitable):
        """Generate text recommendation based on results"""
        if prob_profitable > 80:
            return ("RECOMMENDATION: LOW RISK - Proceed with high confidence. "
                   "There is a very strong probability (>80%) of achieving profitability. "
                   "Consider this a favorable opportunity.")
        elif prob_profitable > 60:
            return ("RECOMMENDATION: MEDIUM RISK - Proceed with caution. "
                   "There is a good probability (60-80%) of success, but contingency "
                   "planning is advised. Monitor key risk factors closely.")
        elif prob_profitable > 40:
            return ("RECOMMENDATION: ELEVATED RISK - Carefully evaluate alternatives. "
                   "Success probability is moderate (40-60%). Consider risk mitigation "
                   "strategies or alternative approaches.")
        else:
            return ("RECOMMENDATION: HIGH RISK - Reconsider this opportunity. "
                   "Success probability is low (<40%). Strong risk mitigation measures "
                   "or alternative strategies are highly recommended.")
    
    def export_to_excel(self, filename):
        """Generate complete Excel workbook with all sheets"""
        # Create all sheets
        self.create_summary_sheet()
        self.create_detailed_results_sheet()
        self.create_statistics_sheet()
        self.create_charts_sheet()
        self.create_scenario_input_sheet()
        
        # Save
        self.wb.save(filename)
        return filename


def export_simulation_to_excel(simulator, results_df, filename="monte_carlo_simulation.xlsx"):
    """
    Convenience function to export simulation results to Excel
    
    Args:
        simulator: MonteCarloSimulator instance
        results_df: Simulation results DataFrame
        filename: Output filename
    
    Returns:
        Path to created file
    """
    exporter = ExcelExporter(simulator, results_df)
    return exporter.export_to_excel(filename)


if __name__ == "__main__":
    print("Excel export module loaded successfully")
