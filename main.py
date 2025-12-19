class InvestmentOptimizer:
    def __init__(self):
        self.stocks = []
        self.bonds_yield = 0.0
        
    def max_profit_1d(self, stocks, budget):
        if not stocks or budget <= 0:
            return 0, []
        
        n = len(stocks)
        dp = [[0] * (budget + 1) for _ in range(n + 1)]
        selected = [[[] for _ in range(budget + 1)] for _ in range(n + 1)]
        
        for i in range(1, n + 1):
            cost, profit = stocks[i-1]
            for j in range(budget + 1):
                if cost > j:
                    dp[i][j] = dp[i-1][j]
                    selected[i][j] = selected[i-1][j].copy()
                else:
                    if dp[i-1][j] > dp[i-1][j-cost] + profit:
                        dp[i][j] = dp[i-1][j]
                        selected[i][j] = selected[i-1][j].copy()
                    else:
                        dp[i][j] = dp[i-1][j-cost] + profit
                        selected[i][j] = selected[i-1][j-cost].copy()
                        selected[i][j].append(i-1)
        
        max_profit = dp[n][budget]
        selected_stocks = [stocks[idx] for idx in selected[n][budget]]
        
        return max_profit, selected_stocks
    
    def max_profit_2d(self, stocks, bonds_yield, total_budget, risk_limit):
        max_stocks_allowed = int(total_budget * risk_limit / 100)
        
        n = len(stocks)
        dp = [[0.0] * (max_stocks_allowed + 1) for _ in range(n + 1)]
        stocks_amount_trace = [[0] * (max_stocks_allowed + 1) for _ in range(n + 1)]
        
        for i in range(1, n + 1):
            cost, profit = stocks[i-1]
            for j in range(max_stocks_allowed + 1):
                dp[i][j] = dp[i-1][j]
                stocks_amount_trace[i][j] = stocks_amount_trace[i-1][j]
                
                if j >= cost:
                    new_value = dp[i-1][j-cost] + profit
                    if new_value > dp[i][j]:
                        dp[i][j] = new_value
                        stocks_amount_trace[i][j] = stocks_amount_trace[i-1][j-cost] + cost
        
        max_profit = 0.0
        optimal_stocks_amount = 0
        
        for j in range(max_stocks_allowed + 1):
            bonds_amount = total_budget - j
            bonds_profit = bonds_amount * bonds_yield
            total_profit = dp[n][j] + bonds_profit
            
            if total_profit > max_profit:
                max_profit = total_profit
                optimal_stocks_amount = j
                optimal_bonds_amount = bonds_amount
        
        optimal_stocks_investment = stocks_amount_trace[n][optimal_stocks_amount]
        
        return max_profit, optimal_stocks_investment, optimal_bonds_amount
    
    def max_profit_1d_optimized(self, stocks, budget):
        dp = [0] * (budget + 1)
        selection = [[] for _ in range(budget + 1)]
        
        for cost, profit in stocks:
            for j in range(budget, cost - 1, -1):
                if dp[j - cost] + profit > dp[j]:
                    dp[j] = dp[j - cost] + profit
                    selection[j] = selection[j - cost] + [(cost, profit)]
        
        max_profit = dp[budget]
        selected_stocks = selection[budget]
        
        return max_profit, selected_stocks

def greedy_algorithm(stocks, budget):
    stocks_sorted = sorted(stocks, key=lambda x: x[1]/x[0], reverse=True)
    total_profit = 0
    selected = []
    remaining = budget
    
    for cost, profit in stocks_sorted:
        if cost <= remaining:
            selected.append((cost, profit))
            total_profit += profit
            remaining -= cost
    
    return total_profit, selected

def main():
    print("=" * 70)
    print("ОПТИМИЗАЦИЯ ИНВЕСТИЦИОННОГО ПОРТФЕЛЯ")
    print("=" * 70)
    
    optimizer = InvestmentOptimizer()
    
    stocks = [(100, 10), (200, 30), (150, 20), (50, 5), (120, 15)]
    bonds_yield = 0.05
    total_budget = 300
    risk_limit = 50
    
    print("\n1. ОДНОМЕРНОЕ ДП (МАКСИМИЗАЦИЯ ПРИБЫЛИ):")
    print("-" * 50)
    print(f"Акции: {stocks}")
    print(f"Бюджет: {total_budget}")
    
    profit_1d, selected_1d = optimizer.max_profit_1d(stocks, total_budget)
    print(f"\nРезультат ДП:")
    print(f"Максимальная прибыль: {profit_1d}")
    print(f"Выбранные акции: {selected_1d}")
    print(f"Затраты: {sum(cost for cost, _ in selected_1d)}")
    
    profit_greedy, selected_greedy = greedy_algorithm(stocks, total_budget)
    print(f"\nЖадный алгоритм:")
    print(f"Прибыль: {profit_greedy}")
    print(f"Выбранные акции: {selected_greedy}")
    print(f"Затраты: {sum(cost for cost, _ in selected_greedy)}")
    
    print("\n2. ДВУМЕРНОЕ ДП (РИСК И ДОХОДНОСТЬ):")
    print("-" * 50)
    print(f"Доходность облигаций: {bonds_yield*100}%")
    print(f"Лимит риска: не более {risk_limit}% в акции")
    
    profit_2d, stocks_amount, bonds_amount = optimizer.max_profit_2d(
        stocks, bonds_yield, total_budget, risk_limit
    )
    
    print(f"\nОптимальное распределение:")
    print(f"В акции: {stocks_amount} ({(stocks_amount/total_budget*100):.1f}%)")
    print(f"В облигации: {bonds_amount} ({(bonds_amount/total_budget*100):.1f}%)")
    print(f"Прибыль от акций: {profit_2d - bonds_amount * bonds_yield:.1f}")
    print(f"Прибыль от облигаций: {bonds_amount * bonds_yield:.1f}")
    print(f"Общая прибыль: {profit_2d:.1f}")
    
    print("\n3. АНАЛИЗ ДЛЯ РАЗНЫХ БЮДЖЕТОВ:")
    print("-" * 50)
    
    budgets = [100, 200, 300, 400, 500]
    print("Бюджет | Прибыль ДП | Прибыль жадный")
    print("-" * 35)
    
    for budget in budgets:
        profit_dp, _ = optimizer.max_profit_1d(stocks, budget)
        profit_greedy, _ = greedy_algorithm(stocks, budget)
        print(f"{budget:6} | {profit_dp:10} | {profit_greedy:12}")
    
    print("\n4. АНАЛИЗ ДЛЯ РАЗНЫХ ЛИМИТОВ РИСКА:")
    print("-" * 50)
    
    risk_limits = [25, 50, 75, 100]
    print("Лимит% | Акции | Облигации | Прибыль")
    print("-" * 40)
    
    for risk in risk_limits:
        profit, stocks_amt, bonds_amt = optimizer.max_profit_2d(
            stocks, bonds_yield, total_budget, risk
        )
        print(f"{risk:6} | {stocks_amt:6} | {bonds_amt:9} | {profit:7.1f}")
    
    print("\n5. ПРИМЕР ИНВЕСТИЦИЙ С БОЛЬШИМ КОЛИЧЕСТВОМ АКТИВОВ:")
    print("-" * 50)
    
    large_portfolio = [
        (80, 12), (150, 25), (200, 35), (90, 18), 
        (120, 22), (180, 30), (70, 10), (160, 28)
    ]
    
    large_budget = 500
    
    profit_large, selected_large = optimizer.max_profit_1d_optimized(large_portfolio, large_budget)
    print(f"Портфель из {len(large_portfolio)} активов")
    print(f"Бюджет: {large_budget}")
    print(f"Максимальная прибыль: {profit_large}")
    print(f"Выбрано активов: {len(selected_large)}")
    print(f"Использовано средств: {sum(cost for cost, _ in selected_large)}")
    
    print("\n6. СРАВНЕНИЕ АЛГОРИТМОВ:")
    print("-" * 50)
    
    test_cases = [
        (stocks, 300),
        (large_portfolio, 500),
        ([(100, 15), (200, 25), (300, 40)], 400)
    ]
    
    for i, (test_stocks, test_budget) in enumerate(test_cases):
        profit_dp, _ = optimizer.max_profit_1d(test_stocks, test_budget)
        profit_greedy, _ = greedy_algorithm(test_stocks, test_budget)
        efficiency = (profit_dp - profit_greedy) / profit_dp * 100 if profit_dp > 0 else 0
        
        print(f"\nТест {i+1}:")
        print(f"  ДП: {profit_dp}, Жадный: {profit_greedy}")
        print(f"  Эффективность ДП выше на: {efficiency:.1f}%")

if __name__ == "__main__":
    main()