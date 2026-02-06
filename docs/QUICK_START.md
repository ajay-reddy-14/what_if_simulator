# ⚡ Quick Start Guide
## Get Your Financial Simulator Running in 5 Minutes

### Option 1: Run the Demo (Fastest)

```bash
# Navigate to project folder
cd financial-simulator

# Run the demo
python demo.py
```

**What you'll get:**
- ✅ Sample simulation results printed to terminal
- ✅ 6 professional charts saved to `outputs/`
- ✅ Interactive Excel workbook (`simulation_report.xlsx`)
- ✅ CSV data files with all results

**Total time: 30 seconds**

---

### Option 2: Interactive Dashboard

```bash
# Install dependencies
pip install -r requirements.txt

# Launch Streamlit app
streamlit run app.py
```

Then open `http://localhost:8501` in your browser.

**What you can do:**
- 🎚️ Adjust parameters with sliders
- 📊 See results update in real-time
- 🔄 Compare multiple scenarios
- 📥 Download results as CSV
- 📈 View 4 different chart types

**Total time: 2 minutes**

---

### Option 3: Custom Python Script

```python
from src.monte_carlo_engine import MonteCarloSimulator, SimulationParameters
from src.visualizations import SimulationVisualizer

# Define your scenario
params = SimulationParameters(
    base_revenue=2_000_000,
    base_cogs_pct=0.55,
    base_opex=400_000,
    revenue_volatility=0.15,
    num_simulations=10_000
)

# Run simulation
sim = MonteCarloSimulator(params)
results = sim.run_simulation()

# Get statistics
stats = sim.get_percentile_values('Net_Profit')
print(f"Expected Profit: ${stats['Mean']:,.0f}")
print(f"90% Confidence: ${stats['P10_Pessimistic']:,.0f} to ${stats['P90_Optimistic']:,.0f}")

# Create visualizations
viz = SimulationVisualizer(results)
viz.plot_profit_distribution('my_analysis.png')
```

---

### File Structure After Running

```
financial-simulator/
├── outputs/
│   ├── profit_distribution.png        # Histogram with percentiles
│   ├── percentile_ranges.png          # Box plot of outcomes
│   ├── risk_zones.png                 # Pie chart of risk categories
│   ├── sensitivity_analysis.png       # Tornado chart
│   ├── executive_dashboard.png        # 4-panel summary
│   ├── scenario_comparison.png        # Side-by-side comparison
│   ├── simulation_report.xlsx         # Interactive Excel workbook
│   ├── full_results.csv               # All 10,000 scenarios
│   └── scenario_comparison.csv        # Scenario summary
```

---

### Understanding the Outputs

#### 1. Terminal Results
```
Expected Profit (Mean): $112,040
Median Profit (P50): $108,382
Best Case (P90): $198,721
Worst Case (P10): $29,833

Probability of Profit: 96.3%
```

**What this means:**
- **Mean**: Average outcome across all scenarios
- **Median (P50)**: Middle value (50% above, 50% below)
- **P90**: You have 90% chance of doing better than this
- **P10**: You have 90% chance of doing worse than this

#### 2. Visualizations

**profit_distribution.png**
- Shows the full range of possible outcomes
- Bell curve = most likely outcomes in the middle
- Tails = unlikely but possible extremes

**sensitivity_analysis.png**
- Shows which variables matter most
- Longer bars = bigger impact on profit
- Focus your efforts on these variables

**scenario_comparison.png**
- Compares different strategies side-by-side
- Green bars = optimistic case
- Red bars = pessimistic case
- Blue = most likely outcome

#### 3. Excel Workbook

**Tabs:**
1. **Executive Summary** - Key metrics and recommendation
2. **Detailed Results** - All 10,000 simulation outcomes
3. **Statistics** - Full statistical summary
4. **Charts & Visualizations** - Embedded charts
5. **What-If Scenarios** - Input sheet for custom analysis

---

### Common Scenarios to Try

#### Scenario 1: Price Increase
```python
params = SimulationParameters(
    base_revenue=1_000_000,
    base_cogs_pct=0.60,
    base_opex=250_000,
    revenue_growth=0.15,      # +15% price increase
    revenue_volatility=0.20   # More uncertainty
)
```

#### Scenario 2: Cost Reduction
```python
params = SimulationParameters(
    base_revenue=1_000_000,
    base_cogs_pct=0.60,
    base_opex=250_000,
    cogs_increase=-0.10,      # -10% cost reduction
    opex_increase=-0.05       # -5% efficiency gain
)
```

#### Scenario 3: Market Expansion
```python
params = SimulationParameters(
    base_revenue=1_000_000,
    base_cogs_pct=0.60,
    base_opex=250_000,
    revenue_growth=0.40,      # +40% revenue potential
    revenue_volatility=0.30,  # High uncertainty
    opex_increase=0.25        # +25% overhead
)
```

---

### Troubleshooting

**Problem:** `ModuleNotFoundError: No module named 'numpy'`
**Solution:** `pip install -r requirements.txt`

**Problem:** Streamlit won't start
**Solution:** Make sure you're in the project directory: `cd financial-simulator`

**Problem:** Charts aren't saving
**Solution:** Check that `outputs/` folder exists: `mkdir outputs`

**Problem:** Excel file won't open
**Solution:** Ensure you have Excel or LibreOffice installed

---

### Next Steps

1. ✅ **Run demo.py** - See it work out of the box
2. 📊 **Review the charts** - Understand the visualizations
3. 🎨 **Try the Streamlit app** - Play with interactive controls
4. 🔄 **Modify parameters** - Test your own scenarios
5. 📚 **Read the README** - Understand the methodology
6. 🎯 **Review PRESENTATION_GUIDE** - Prepare for interviews

---

### Key Parameters Explained

| Parameter | What It Is | Typical Range |
|-----------|------------|---------------|
| `base_revenue` | Expected annual revenue | $100K - $100M |
| `base_cogs_pct` | Cost of goods as % of revenue | 30% - 80% |
| `base_opex` | Fixed operating expenses | $10K - $10M |
| `revenue_volatility` | How uncertain is revenue? | 5% - 30% |
| `cogs_volatility` | How much do costs vary? | 5% - 20% |
| `opex_volatility` | How stable are expenses? | 3% - 15% |
| `revenue_growth` | % change in revenue | -50% to +100% |
| `cogs_increase` | % change in costs | -30% to +50% |
| `opex_increase` | % change in expenses | -30% to +50% |
| `num_simulations` | How many scenarios to run | 1,000 - 50,000 |

**Higher volatility = more uncertainty = wider outcome range**

---

### Tips for Best Results

✅ **Start conservative** - Use realistic volatility (10-15%)

✅ **Compare multiple scenarios** - Don't rely on just one analysis

✅ **Validate assumptions** - Ask: "Does this pass the smell test?"

✅ **Focus on decisions** - What action does this analysis support?

✅ **Iterate quickly** - Run multiple simulations to build intuition

❌ **Don't over-precision** - "Expected profit of $112,040.37" is silly

❌ **Don't ignore P10** - Worst case matters for risk management

❌ **Don't use garbage inputs** - "Garbage in, garbage out" applies

---

### Getting Help

- 📖 **Full documentation**: See `README.md`
- 🎯 **Interview prep**: See `docs/PRESENTATION_GUIDE.md`
- 💻 **Code examples**: See `examples.py`
- 🐛 **Issues**: Open a GitHub issue
- 📧 **Questions**: your.email@example.com

---

**Ready? Let's run it:**

```bash
python demo.py
```

🚀 **Your analysis will be complete in 30 seconds!**
