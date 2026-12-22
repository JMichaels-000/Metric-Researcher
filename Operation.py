import math
from yahooquery import Ticker


sector_map = {"Basic Materials": "IYM",
        "Consumer Cyclical" : "IYC",
        "Financial Services" : "IYF",
        "Real Estate" : "IYR",
        "Consumer Defensive": "IYK",
        "Healthcare": "IYH",
        "Utilities" : "IDU",
        "Communication Services" : "IYZ",
        "Energy" : "XLE",
        "Industrials" : "IYJ",
        "Technology" : "IYW",
}

def get_total_metrics(stock, fund):
    print(f"=========== Valuation Ratios ============================")
    print(f"PE Ratio---   {stock.pe_ratio:>8.2f}   Average: {fund.pe_ratio:>8.2f}(TTM)")
    print(f"PEG Ratio--   {stock.peg_ratio:>8.2f}   Average: {fund.peg_ratio:>8.2f}(5yr Expected)")
    print(f"PS Ratio---   {stock.ps_ratio:>8.2f}   Average: {fund.ps_ratio:>8.2f}(TTM")
    print(f"PB Ratio---   {stock.pb_ratio:>8.2f}   Average: {fund.pb_ratio:>8.2f}(Latest Quarter)")
    print(f"P/FCF Ratio   {stock.pfcf_ratio:>8.2f}   Average: {fund.pfcf_ratio:>8.2f}(TTM)")
    print(f"=========== Profitability Ratios ========================")
    print(f"Net Margin   {stock.net_margin:>8.2f}%   Average: {fund.net_margin:>8.2f}%(TTM)")
    print(f"ROA-------   {stock.roa:>8.2f}%   Average: {fund.roa:>8.2f}%")
    print(f"ROE-------   {stock.roe:>8.2f}%   Average: {fund.roe:>8.2f}%")
    print(f"ROIC------   {stock.roic:>8.2f}%   Average: {fund.roic:>8.2f}%")
    print(f"========== Financial Strength Ratios (Latest Quarter) ====================")
    print(f"DE-----------   {stock.de_ratio:>8.2f}   Average: {fund.de_ratio:>8.2f}")
    print(f"Current Ratio   {stock.current_ratio:>8.2f}   Average: {fund.current_ratio:>8.2f}")
    print(f"Quick Ratio--   {stock.quick_ratio:>8.2f}   Average: {fund.quick_ratio:>8.2f}")
    print(f"Cash Ratio---   {stock.cash_ratio:>8.2f}   Average: {fund.cash_ratio:>8.2f}")
    print("=========== Financial Growth (4 YRS) =============================")
    print(f"Revenue---- {stock.revenue_growth:>8.2f}%   Average: {fund.revenue_growth:>8.2f}%")
    print(f"Net Income- {stock.net_income_growth:>8.2f}%   Average: {fund.net_income_growth:>8.2f}%")
    print(f"FCF-------- {stock.fcf_growth:>8.2f}%   Average: {fund.fcf_growth:>8.2f}%")
    print(f"Asset------ {stock.asset_growth:>8.2f}%   Average: {fund.asset_growth:>8.2f}%")
    print(f"Liabilities {stock.liabilities_growth:>8.2f}%   Average: {fund.liabilities_growth:>8.2f}%")
    print(f"Debt------- {stock.total_debt_growth:>8.2f}%   Average: {fund.total_debt_growth:>8.2f}%")
    print(f"Shares----- {stock.shares_growth:>8.2f}%   Average: {fund.shares_growth:>8.2f}%")
    print("=========== Cash Flow (4 YRS) ====================================")
    print(f"Operating {stock.operating_cash_change:>8.2f}%   Average: {fund.operating_cash_change:>8.2f}%")
    print(f"Investing {stock.investing_cash_change:>8.2f}%   Average: {fund.investing_cash_change:>8.2f}%")
    print(f"Financing {stock.financial_cash_change:>8.2f}%   Average: {fund.financial_cash_change:>8.2f}%")
    print("==========================================================")


def get_top_holdings(sector):
    if sector_map.get(sector) == "None":
        print("ERROR: corresponding etf not found.")
    else:
        fund = Ticker(sector_map.get(sector))
        symbols = fund.fund_top_holdings['symbol'].tolist()
        return symbols

def find_fund_average(holdings, metric):
    total = sum(getattr(stock, metric) for stock in holdings)
    return total / len(holdings)

def pull(module, name, period):
    try:
        item = module[name].iloc[period]
        item = check_for_nan(item, module, name, period)
        return item
    except KeyError:
        return 0
    except IndexError:
        return 0

def check_for_nan(item , module, name, period):
    flag = True
    shift = 1
    while flag is True:
        if math.isnan(float(item)) :
            item = module[name].iloc[period + shift]
            shift += 1
        else:
            flag = not flag
    return item

def divide_ratio(x, y):
    if y == 0:
        return 0
    else:
        z = x / y
        return z

def pull_basic (module, symbol_key, name):
    try:
        item = module[symbol_key][name]
        return item
    except KeyError:
        return 0

def find_average (module, name, last_periods):
    total = 0
    for period in range(1, last_periods + 1):
        try:
            total += pull(module, name, period * -1)
        except (IndexError , TypeError):
            total += 0
    average = total / last_periods
    return average


def find_growth(old_value, new_value):
    if old_value == 0:
        return 0
    growth_rate = (new_value - old_value) / abs(old_value) * 100
    return growth_rate







