import Operation

class Fund:
    def __init__(self):
        self.holdings = []
        self.pe_ratio = 0
        self.peg_ratio = 0
        self.ps_ratio = 0
        self.pb_ratio = 0
        self.pfcf_ratio = 0
        self.net_margin = 0
        self.roa = 0
        self.roe = 0
        self.roic = 0
        self.de_ratio = 0
        self.current_ratio = 0
        self.quick_ratio = 0
        self.cash_ratio = 0
        self.revenue_growth = 0.00
        self.net_income_growth = 0.00
        self.fcf_growth = 0.00
        self.asset_growth = 0.00
        self.liabilities_growth = 0.00
        self.total_debt_growth = 0.00
        self.shares_growth = 0.00
        self.operating_cash_change = 0.00
        self.investing_cash_change = 0.00
        self.financial_cash_change = 0.00

    def add_to_holdings(self, stock):
        self.holdings.append(stock)


    def get_average(self):
        self.pe_ratio   =  Operation.find_fund_average(self.holdings, 'pe_ratio')
        self.peg_ratio  =  Operation.find_fund_average(self.holdings, 'peg_ratio')
        self.ps_ratio   =  Operation.find_fund_average(self.holdings, 'ps_ratio')
        self.pb_ratio   =  Operation.find_fund_average(self.holdings, 'pb_ratio')
        self.pfcf_ratio =  Operation.find_fund_average(self.holdings, 'pfcf_ratio')
        self.net_margin =  Operation.find_fund_average(self.holdings, 'net_margin')
        self.roa        =  Operation.find_fund_average(self.holdings, 'roa')
        self.roe        =  Operation.find_fund_average(self.holdings, 'roe')
        self.roic       =  Operation.find_fund_average(self.holdings, 'roic')
        self.de_ratio         =  Operation.find_fund_average(self.holdings, 'de_ratio')
        self.current_ratio =  Operation.find_fund_average(self.holdings, 'current_ratio')
        self.quick_ratio   =  Operation.find_fund_average(self.holdings, 'quick_ratio')
        self.cash_ratio    =  Operation.find_fund_average(self.holdings, 'cash_ratio')
        self.revenue_growth = Operation.find_fund_average(self.holdings, 'revenue_growth')
        self.net_income_growth = Operation.find_fund_average(self.holdings, 'net_income_growth')
        self.fcf_growth = Operation.find_fund_average(self.holdings, 'fcf_growth')
        self.asset_growth =  Operation.find_fund_average(self.holdings, 'asset_growth')
        self.liabilities_growth = Operation.find_fund_average(self.holdings, 'liabilities_growth')
        self.total_debt_growth =  Operation.find_fund_average(self.holdings, 'total_debt_growth')
        self.shares_growth = Operation.find_fund_average(self.holdings, 'shares_growth')
        self.operating_cash_change = Operation.find_fund_average(self.holdings, 'operating_cash_change')
        self.investing_cash_change = Operation.find_fund_average(self.holdings, 'investing_cash_change')
        self.financial_cash_change = Operation.find_fund_average(self.holdings, 'financial_cash_change')

    def get_metrics(self):
        print(f"=========== Fund AVG Valuation Ratios ============================")
        print(f"PE Ratio: {self.pe_ratio:.2f} (TTM)")
        print(f"PEG Ratio: {self.peg_ratio:.2f} (5yr Expected)")
        print(f"PS Ratio: {self.ps_ratio:.2f} (TTM)")
        print(f"PB Ratio: {self.pb_ratio:.2f} (Latest Quarter)")
        print(f"P/FCF Ratio: {self.pfcf_ratio:.2f} (TTM)")
        print(f"=========== Fund AVG Profitability Ratios ========================")
        print(f"Net Margin: {self.net_margin:.2f}% (TTM)")
        print(f"ROA: {self.roa:.2f}%")
        print(f"ROE: {self.roe:.2f}% ")
        print(f"ROIC: {self.roic:.2f}%")
        print(f"========== Fund AVG Financial Strength Ratios ====================")
        print(f"DE: {self.de_ratio:.2f} (Latest Quarter)")
        print(f"Current Ratio: {self.current_ratio:.2f} (Latest Quarter)")
        print(f"Quick Ratio: {self.quick_ratio:.2f} (Latest Quarter)")
        print(f"Cash Ratio {self.cash_ratio:.2f} (Latest Quarter)")
        print("=========== Fund AVG Financial Growth =============================")
        print(f"Revenue Growth: {self.revenue_growth:.2f}%")
        print(f"Net Income: {self.net_income_growth:.2f}%")
        print(f"FCF Growth: {self.fcf_growth:.2f}%")
        print(f"Asset Growth: {self.asset_growth:.2f}%")
        print(f"Liabilities Growth: {self.liabilities_growth:.2f}%")
        print(f"Debt Growth {self.total_debt_growth:.2f}%")
        print(f"Share Growth {self.shares_growth:.2f}%")
        print("=========== Cash Flow ====================================")
        print(f"Operating Cash Change: {self.operating_cash_change:.2f}%")
        print(f"Investing Cash Change: {self.investing_cash_change:.2f}%")
        print(f"Financial Cash Change: {self.financial_cash_change:.2f}%")
        print("==========================================================")





    """
        def get_metrics(self):
        print(f"=========== Valuation Ratios ============================")
        print(f"PE Ratio: {self.pe_ratio:.2f} (TTM)")
        print(f"PEG Ratio: {self.peg_ratio:.2f} (5yr Expected)")
        print(f"PS Ratio: {self.ps_ratio:.2f} (TTM)")
        print(f"PB Ratio: {self.pb_ratio:.2f} (Latest Quarter)")
        print(f"P/FCF Ratio: {self.pfcf_ratio:.2f} (TTM)")
        print(f"=========== Profitability Ratios ========================")
        print(f"Net Margin: {self.net_margin:.2f}% (TTM)")
        print(f"ROA: {self.roa:.2f}%")
        print(f"ROE: {self.roe:.2f}% ")
        print(f"ROIC: {self.roic:.2f}%")
        print(f"========== Financial Strength Ratios ====================")
        print(f"DE: {self.de_ratio:.2f} (Latest Quarter)")
        print(f"Current Ratio: {self.current_ratio:.2f} (Latest Quarter)")
        print(f"Quick Ratio: {self.quick_ratio:.2f} (Latest Quarter)")
        print(f"Cash Ratio {self.cash_ratio:.2f} (Latest Quarter)")
        print("=========== Financial Growth =============================")
        print(f"Revenue Growth: {self.revenue_growth:.2f}%")
        print(f"Net Income: {self.net_income_growth:.2f}%")
        print(f"FCF Growth: {self.fcf_growth:.2f}%")
        print(f"Asset Growth: {self.asset_growth:.2f}%")
        print(f"Liabilities Growth: {self.liabilities_growth:.2f}%")
        print(f"Debt Growth {self.total_debt_growth:.2f}%")
        print(f"Share Growth {self.shares_growth:.2f}%")
        print("=========== Cash Flow ====================================")
        print(f"Operating Cash Change: {self.operating_cash_change:.2f}%")
        print(f"Investing Cash Change: {self.investing_cash_change:.2f}%")
        print(f"Financial Cash Change: {self.financial_cash_change:.2f}%")
        print("==========================================================")

    """
