# 📊 Strategic What-If Financial Simulator
### Monte Carlo Simulation for Data-Driven Business Decisions

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

A professional-grade Monte Carlo simulation tool for strategic financial analysis. Goes beyond static reports to model uncertainty and help decision-makers understand the full range of possible outcomes.

## 🎯 The Problem

Traditional financial models give you one number: "Expected profit will be $500,000." But in reality:
- What if shipping costs rise by 10%?
- What's the probability we'll actually be profitable?
- What's our worst-case scenario?
- Which variables have the biggest impact on our success?

**This tool answers those questions.**

## 💡 What It Does

Instead of a single "perfect" forecast, this simulator:
- **Generates 10,000 possible outcomes** based on your inputs and their uncertainties
- **Quantifies risk** with probability distributions (not just averages)
- **Identifies key drivers** through sensitivity analysis
- **Compares scenarios** to evaluate strategic options
- **Provides executive-ready visualizations** for client presentations

## 🚀 Quick Start

### Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/financial-simulator.git
cd financial-simulator

# Install dependencies
pip install -r requirements.txt
```

### Run the Interactive Dashboard

```bash
streamlit run app.py
```

Then open http://localhost:8501 in your browser.

### Run Example Scenarios

```bash
python examples.py
```

## 📁 Project Structure

```
financial-simulator/
├── app.py                      # Streamlit interactive dashboard
├── examples.py                 # Pre-built use case demonstrations
├── requirements.txt            # Python dependencies
├── README.md                   # This file
├── src/
│   ├── monte_carlo_engine.py  # Core simulation engine
│   ├── visualizations.py      # Publication-ready charts
│   └── excel_export.py        # Excel workbook generation
├── outputs/                    # Generated reports and charts
└── docs/                       # Additional documentation
```

## 🎓 How It Works

### 1. Monte Carlo Simulation

The tool uses **Monte Carlo simulation**, a statistical technique that:

1. Takes your base assumptions (revenue, costs, etc.)
2. Adds realistic uncertainty ranges to each input
3. Runs thousands of simulations with random variations
4. Generates a probability distribution of outcomes

**Example:** Instead of saying "Revenue will be $1M," you say:
- Base expectation: $1M
- Uncertainty: ±15% standard deviation
- Result: 10,000 scenarios ranging from $700K to $1.3M

### 2. Key Features

#### Risk Quantification
- **Probability of profitability**: 85% chance of profit
- **Value at Risk**: 90% confident we won't lose more than $50K
- **Expected Value**: $275K average profit across all scenarios

#### Sensitivity Analysis
Identifies which variables matter most:
- Revenue has 0.85 correlation with profit → **High impact**
- OpEx has 0.32 correlation → **Medium impact**
- Focus your efforts on what moves the needle

#### Scenario Comparison
Compare multiple strategies side-by-side:
- **Status quo** vs. **Expansion** vs. **Cost cutting**
- See probabilities, ranges, and trade-offs
- Make data-informed decisions

## 💼 Use Cases

### 1. Pricing Strategy
**Question:** Should we raise prices by 15%?

**Analysis:** 
- Model current pricing vs. 15% increase with expected 8% volume loss
- Compare profit distributions and success probabilities
- **Result:** 72% chance of higher profit → Recommend proceeding

### 2. Supplier Negotiation
**Question:** What if shipping costs rise 10%?

**Analysis:**
- Scenario A: Absorb costs → Expected profit drops to $180K
- Scenario B: Pass 5% to customers → Expected profit $225K
- **Result:** Hybrid approach maintains 78% success probability

### 3. Market Expansion
**Question:** Should we enter a new geographic market?

**Analysis:**
- Higher revenue potential (+40%) vs. higher risk (±25% volatility)
- Compare to organic growth in existing market (+5%, ±8% volatility)
- **Result:** 65% success rate with expansion, but check downside scenarios

### 4. Capital Investment
**Question:** Is $1M automation investment worth it?

**Analysis:**
- Calculate expected annual savings from 15% COGS reduction
- Determine payback period distribution
- **Result:** 2.3-year median payback → Strong ROI

## 📊 Output Examples

### Visual Outputs

The tool generates publication-quality charts:

1. **Profit Distribution** - Histogram showing range of outcomes with percentiles
2. **Risk Zones** - Pie chart showing probability of different outcome categories
3. **Sensitivity Analysis** - Tornado chart ranking variable importance
4. **Scenario Comparison** - Side-by-side bars comparing strategies
5. **Executive Dashboard** - Comprehensive 4-panel summary

### Excel Export

Interactive workbook with:
- Executive summary with key metrics
- Full simulation results (all 10,000 scenarios)
- Statistical summary tables
- Charts and visualizations
- What-if input sheet for scenario testing

## 🔧 Technical Implementation

### Core Technologies

- **Python 3.8+** - Core language
- **NumPy** - Statistical distributions and random sampling
- **Pandas** - Data manipulation and analysis
- **Matplotlib/Seaborn** - Professional visualizations
- **Streamlit** - Interactive web dashboard
- **OpenPyXL** - Excel workbook generation

### Key Algorithms

**Monte Carlo Engine:**
```python
# Generate random samples from normal distribution
revenue_samples = np.random.normal(
    loc=base_revenue,
    scale=base_revenue * volatility,
    size=num_simulations
)

# Calculate financial metrics for each scenario
net_profit = (revenue * (1 - cogs_pct) - opex) * tax_rate
```

**Risk Metrics:**
- Percentiles (P10, P25, P50, P75, P90)
- Value at Risk (VaR)
- Probability of loss
- Standard deviation (volatility)

**Sensitivity Analysis:**
- Pearson correlation coefficients
- Impact scoring
- Variable ranking

## 🎯 Why This Project Stands Out

### For Data Analyst Internship Applications

This project demonstrates:

1. **Strategic Thinking** - Moves beyond historical analysis to future decision-making
2. **Business Acumen** - Understands client needs for uncertainty quantification
3. **Technical Skills** - Advanced Python, statistics, data visualization
4. **Communication** - Client-ready outputs with clear recommendations
5. **Real-World Application** - Solves actual consulting challenges

### Compared to Typical Projects

| Typical Project | This Project |
|----------------|--------------|
| Analyze past sales data | Model future scenarios with uncertainty |
| Show one forecast | Show 10,000 possible outcomes |
| "Revenue will be X" | "85% chance revenue will be X±Y" |
| Static charts | Interactive dashboard |
| PDF report | Excel + Python + Streamlit |

## 📈 Extending the Project

### Potential Enhancements

1. **Add more distributions**: Uniform, triangular, log-normal
2. **Time series analysis**: Multi-year projections
3. **Correlation modeling**: Account for correlated variables
4. **Optimization**: Find optimal input values
5. **Machine learning**: Use historical data to estimate parameters
6. **API integration**: Pull live market data
7. **Multi-currency**: Handle forex risk

### Custom Use Cases

The framework is flexible. Adapt it for:
- Real estate investment analysis
- Project portfolio management
- Insurance risk modeling
- Supply chain optimization
- Marketing campaign ROI
- HR budget forecasting

## 🤝 Contributing

Contributions welcome! Areas for improvement:
- Additional probability distributions
- More sophisticated sensitivity analysis
- Time-series forecasting
- Machine learning integration
- Additional export formats (PDF reports, PowerPoint)

## 📚 Learning Resources

**Monte Carlo Simulation:**
- "Risk Analysis in Capital Investment" by Savage
- Coursera: Monte Carlo Methods in Finance

**Python for Finance:**
- "Python for Finance" by Hilpisch
- DataCamp: Financial Analytics in Python

**Data Visualization:**
- "Storytelling with Data" by Nussbaumer Knaflic
- Edward Tufte's visualization principles

## 📝 License

MIT License - feel free to use for personal or commercial projects

## 👨‍💻 Author

Built by [Your Name] as a portfolio project for Data Analyst internship applications

**Contact:**
- Email: your.email@example.com
- LinkedIn: linkedin.com/in/yourprofile
- GitHub: github.com/yourusername

## 🙏 Acknowledgments

- Inspired by real consulting work at McKinsey, BCG, and Bain
- Thanks to the Python data science community
- Built with best practices from "Effective Python" and "Clean Code"

---

## 🚀 Next Steps

1. **Run the examples**: `python examples.py`
2. **Try the dashboard**: `streamlit run app.py`
3. **Customize for your use case**: Edit parameters in `src/monte_carlo_engine.py`
4. **Generate your first report**: Follow Use Case #1 in examples

**Questions?** Open an issue or reach out directly!

---

*"The best decisions are made with data, not gut feelings. But data without uncertainty is fiction."*
