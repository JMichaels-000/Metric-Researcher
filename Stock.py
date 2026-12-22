import Operation


class Stock:
    def __init__(self, symbol, name):
        ##-- General Modules

        ##-- self.modules = symbol.get_modules("price valuation_measures")
        ##--self.price_module = self.modules['price']
        self.price_data = symbol.price
        self.name = name
        self.valuation_measures = symbol.valuation_measures
        ##-- Quarterly Modules
        self.q_income_stmt = symbol.income_statement(frequency="q")
        self.q_balance_sheet = symbol.balance_sheet(frequency='q')
        self.q_cash_flow_stmt = symbol.cash_flow(frequency="q")
        ##-- Annual Modules
        self.a_income_stmt = symbol.income_statement(frequency="a",trailing = False)
        self.a_balance_sheet = symbol.balance_sheet(frequency="a")
        self.a_cash_flow_stmt =  symbol.cash_flow(frequency="a", trailing = False)
        ##-------------------------------- Compile Information
        self.current_price = Operation.pull_basic(self.price_data, self.name, 'regularMarketPrice')
        self.market_cap = Operation.pull(self.valuation_measures, 'MarketCap', -1)
        ## -- PE Ratio
        self.diluted_ttm_eps = Operation.pull(self.q_income_stmt , 'DilutedEPS', -1)
        self.pe_ratio = Operation.divide_ratio(self.current_price, self.diluted_ttm_eps)
        ## -- PEG Ratio
        self.peg_ratio = Operation.pull(self.valuation_measures, 'PegRatio', -1)
        ## -- PS Ratio
        self.ttm_total_revenue = Operation.pull(self.q_income_stmt, 'TotalRevenue', -1)
        self.ttm_diluted_avg_shares = Operation.pull(self.q_income_stmt, 'DilutedAverageShares', -1)
        self.ttm_revenue_per_share = Operation.divide_ratio(self.ttm_total_revenue, self.ttm_diluted_avg_shares)
        self.ps_ratio = Operation.divide_ratio(self.current_price, self.ttm_revenue_per_share)
        ## -- PB Ratio
        self.lq1_stockholders_equity = Operation.pull(self.q_balance_sheet, 'StockholdersEquity', -1)
        self.pb_ratio = Operation.divide_ratio(self.market_cap ,  self.lq1_stockholders_equity)
        ## -- P-FCF Ratio
        self.ttm_free_cash_flow = Operation.pull(self.q_cash_flow_stmt , 'FreeCashFlow', -1)
        self.fcf_per_share = Operation.divide_ratio(self.ttm_free_cash_flow, self.ttm_diluted_avg_shares)
        self.pfcf_ratio = Operation.divide_ratio(self.current_price, self.fcf_per_share)
        ## -- Net-Margin
        self.ttm_net_income = Operation.pull(self.q_income_stmt, 'NetIncome', - 1)
        self.net_margin = Operation.divide_ratio(self.ttm_net_income , self.ttm_total_revenue) * 100
        ## -- Return On Assets
        self.ttm_average_total_assets = Operation.find_average(self.q_balance_sheet,'TotalAssets', 4)
        self.roa = Operation.divide_ratio(self.ttm_net_income ,self.ttm_average_total_assets ) * 100
        ## -- Return On Equity
        self.ttm_average_stockholders_equity = Operation.find_average(self.q_balance_sheet,
                                                            'StockholdersEquity', 4)
        self.roe = Operation.divide_ratio(self.ttm_net_income , self.ttm_average_stockholders_equity ) * 100
        ## ---------> Return On Invested Capital
        ## -- NOPAT
        self.ttm_tax_provision = Operation.pull(self.q_income_stmt,'TaxProvision',-1)
        self.ttm_operating_income = Operation.pull(self.q_income_stmt,'OperatingIncome',-1)
        self.ttm_tax_income = Operation.pull(self.q_income_stmt,'PretaxIncome',-1)
        self.effective_tax_rate = Operation.divide_ratio(self.ttm_tax_provision, self.ttm_tax_income)
        self.no_pat = self.ttm_operating_income * (1 - self.effective_tax_rate)
        ## -- Invested Capital
        ## Current Assets
        self.ly1_annual_current_assets = Operation.pull(self.a_balance_sheet, 'CurrentAssets', -1)
        self.ly2_annual_current_assets = Operation.pull(self.a_balance_sheet, 'CurrentAssets', -2)
        ## ->
        self.ly1_annual_cash_and_equivalents = Operation.pull(self.a_balance_sheet,'CashAndCashEquivalents', -1)
        self.ly2_annual_cash_and_equivalents = Operation.pull(self.a_balance_sheet,'CashAndCashEquivalents', -2)
        ## ->
        self.ly1_annual_current_liabilities = Operation.pull(self.a_balance_sheet, 'CurrentLiabilities', -1)
        self.ly2_annual_current_liabilities = Operation.pull(self.a_balance_sheet, 'CurrentLiabilities', -2)
        ## ->
        self.ly1_annual_total_assets = Operation.pull(self.a_balance_sheet, 'TotalAssets',-1)
        self.ly2_annual_total_assets = Operation.pull(self.a_balance_sheet, 'TotalAssets',-2)
        ## ->
        self.ly1_annual_payable_accrued = Operation.pull(self.a_balance_sheet, 'PayablesAndAccruedExpenses', -1)
        self.ly2_annual_payable_accrued = Operation.pull(self.a_balance_sheet, 'PayablesAndAccruedExpenses', -2)
        ## ->
        self.ly1_extra_cash = (self.ly1_annual_cash_and_equivalents -
                          max(0,
                              self.ly1_annual_current_liabilities - self.ly1_annual_current_assets +
                              self.ly1_annual_cash_and_equivalents))
        self.ly2_extra_cash = (self.ly2_annual_cash_and_equivalents -
                          max(0, self.ly2_annual_current_liabilities -
                              self.ly2_annual_current_assets + self.ly2_annual_cash_and_equivalents))
        ## ->
        self.ly1_invested_capital = (self.ly1_annual_total_assets - self.ly1_annual_payable_accrued) - self.ly1_extra_cash
        self.ly2_invested_capital = (self.ly2_annual_total_assets - self.ly2_annual_payable_accrued) - self.ly2_extra_cash
        self.annual_average_invested_capital = (self.ly1_invested_capital + self.ly2_invested_capital) / 2
        ## -->
        self.roic = Operation.divide_ratio(self.no_pat , self.annual_average_invested_capital ) * 100
        ## --> Debt to Equity Ratio
        self.lq1_total_debt = Operation.pull(self.q_balance_sheet, 'TotalDebt', -1)
        self.lq1_total_current_liabilities = Operation.pull(self.q_balance_sheet, 'CurrentLiabilities', -1)
        self.de_ratio = Operation.divide_ratio(self.lq1_total_debt , self.lq1_stockholders_equity)
        ## --> Current Ratio
        self.lq1_total_current_assets = Operation.pull(self.q_balance_sheet ,'CurrentAssets' , -1 )

        self.current_ratio = Operation.divide_ratio(self.lq1_total_current_assets, self.lq1_total_current_liabilities)
        ## --> Quick Ratio
        self.lq1_inventory = Operation.pull(self.q_balance_sheet, 'Inventory',  -1)
        self.quick_ratio = Operation.divide_ratio((self.lq1_total_current_assets - self.lq1_inventory), self.lq1_total_current_liabilities)
        ## --> Cash Ratio
        self.lq1_cash_and_equivalents = Operation.pull(self.q_balance_sheet,
                                                        'CashCashEquivalentsAndShortTermInvestments', -1)
        self.cash_ratio = self.lq1_cash_and_equivalents / self.lq1_total_current_liabilities
        ##  ------------------------ Financial Growth Ratios -----------------------------------------------------
        # Revenue
        self.lym_revenue = Operation.pull(self.a_income_stmt, 'TotalRevenue', 0)
        self.ly1_revenue = Operation.pull(self.a_income_stmt, 'TotalRevenue',       -1)
        self.revenue_growth =  Operation.find_growth(self.lym_revenue, self.ly1_revenue )
        # Net Income
        self.lym_net_income = Operation.pull(self.a_income_stmt, 'NetIncome',   0)
        self.ly1_net_income = Operation.pull(self.a_income_stmt, 'NetIncome',        -1)
        self.net_income_growth = Operation.find_growth(self.lym_net_income, self.ly1_net_income)
        # FCF
        self.lym_fcf = Operation.pull(self.a_cash_flow_stmt, 'FreeCashFlow', 0 )
        self.ly1_fcf = Operation.pull(self.a_cash_flow_stmt, 'FreeCashFlow', -1)
        self.fcf_growth = Operation.find_growth(self.lym_fcf, self.ly1_fcf)
        # Assets
        self.lym_Assets = Operation.pull(self.a_balance_sheet, 'TotalAssets', 0)
        self.ly1_Assets = Operation.pull(self.a_balance_sheet, 'TotalAssets', -1)
        self.asset_growth = Operation.find_growth(self.lym_Assets, self.ly1_Assets)
        # Liabilities
        self.lym_Liabilities = Operation.pull(self.a_balance_sheet, 'TotalLiabilitiesNetMinorityInterest',0)
        self.ly1_Liabilities = Operation.pull(self.a_balance_sheet, 'TotalLiabilitiesNetMinorityInterest', -1)
        self.liabilities_growth = Operation.find_growth(self.lym_Liabilities, self.ly1_Liabilities)
        # Total Debt
        self.lym_total_debt = Operation.pull(self.a_balance_sheet, 'TotalDebt', 0)
        self.ly1_total_debt = Operation.pull(self.a_balance_sheet, 'TotalDebt', -1)
        self.total_debt_growth = Operation.find_growth(self.lym_total_debt, self.ly1_total_debt)
        # Shares ShareIssued
        self.lym_shares_issued = Operation.pull(self.a_balance_sheet,'ShareIssued', 0)
        self.ly1_shares_issued = Operation.pull(self.a_balance_sheet, 'ShareIssued' ,-1)
        self.shares_growth = Operation.find_growth(self.lym_shares_issued, self.ly1_shares_issued)
        ##  ------------------------- Cash Flow Ratios -----------------------------------------------------------

        # Operating Cash Flow
        self.lym_operating_cash_flow = Operation.pull(self.a_cash_flow_stmt,
                                                      'CashFlowFromContinuingOperatingActivities', 0)
        self.ly1_operating_cash_flow = Operation.pull(self.a_cash_flow_stmt,
                                                      'CashFlowFromContinuingOperatingActivities' ,-1)
        self.operating_cash_change = Operation.find_growth(self.lym_operating_cash_flow, self.ly1_operating_cash_flow )
        # Investing Cash Flow
        self.lym_investing_cash_flow = Operation.pull(self.a_cash_flow_stmt,
                                                      'CashFlowFromContinuingInvestingActivities', 0)
        self.ly1_investing_cash_flow = Operation.pull(self.a_cash_flow_stmt,
                                                      'CashFlowFromContinuingInvestingActivities', -1)
        self.investing_cash_change = Operation.find_growth(self.lym_investing_cash_flow, self.ly1_investing_cash_flow)
        # Financing Cash Flow
        self.lym_financing_cash_flow = Operation.pull(self.a_cash_flow_stmt,
                                                      'CashFlowFromContinuingFinancingActivities', 0)
        self.ly1_financing_cash_flow = Operation.pull(self.a_cash_flow_stmt,
                                                      'CashFlowFromContinuingFinancingActivities', -1)
        self.financial_cash_change = Operation.find_growth(self.lym_financing_cash_flow , self.ly1_financing_cash_flow)
        print(f">Stock {name} compiled.....")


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