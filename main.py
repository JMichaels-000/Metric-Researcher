from yahooquery import Ticker
import Fund, Stock, FinancialStock, Operation
# -- Value in IPO Stocks, or companies with only three years of data.
# -- pyinstaller --onefile main.py
"""
Program works for non financial sector stocks and calculates the averages correctly but currently needs 9 calls per
ticker to do so. This is approximately adding 3 seconds to each call.
"""

def format_request(symbol, sector, symbol_key):
    if sector == "Financial Services":
        stock = FinancialStock.FStock(symbol, symbol_key)
    else:
        stock = Stock.Stock(symbol, symbol_key)
        fund = Fund.Fund()
        ishares_fund = Operation.get_top_holdings(sector)
        for holding in ishares_fund:
            holding_symbol = Ticker(holding , session= symbol.session, crumb= symbol.crumb)
            holding_symbol_key = list(holding_symbol.summary_profile.keys())[0]
            holding_stock = Stock.Stock(holding_symbol, holding_symbol_key)
            fund.add_to_holdings(holding_stock)
        fund.get_average()
        Operation.get_total_metrics(stock, fund)



symbol = input(">Enter Ticker")
symbol = Ticker(symbol)
symbol_key = list(symbol.summary_profile.keys())[0]
sector = symbol.summary_profile[symbol_key]['sector']
format_request(symbol, sector, symbol_key)
input("Press Enter to exit...")