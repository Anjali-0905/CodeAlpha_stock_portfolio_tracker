"""
╔══════════════════════════════════════════════════════════════╗
║        Stock Portfolio Tracker — CodeAlpha Task 2           ║
║         Dictionary + File Handling + OOP Style              ║
╚══════════════════════════════════════════════════════════════╝
Features:
  - Add / Remove Stocks
  - Hardcoded Stock Prices Dictionary
  - Total Investment Calculation
  - Profit / Loss Calculation (buy price vs current price)
  - Portfolio Table Display
  - Percentage of each stock in portfolio
  - Save to .txt and .csv file
"""

import csv
import datetime
import os

# ─────────────────────────────────────────────
#  HARDCODED STOCK PRICES (Current Market Price)
# ─────────────────────────────────────────────
STOCK_PRICES = {
    "AAPL":  182.50,   # Apple
    "TSLA":  248.00,   # Tesla
    "GOOGL": 175.30,   # Google
    "MSFT":  415.20,   # Microsoft
    "AMZN":  192.80,   # Amazon
    "META":  505.60,   # Meta
    "NFLX":  635.40,   # Netflix
    "NVDA":  875.00,   # NVIDIA
    "RELIANCE": 2950.00,  # Reliance Industries (NSE)
    "TCS":   3850.00,  # TCS (NSE)
    "INFY":  1475.00,  # Infosys (NSE)
    "WIPRO":  480.00,  # Wipro (NSE)
    "HDFCBANK": 1620.00, # HDFC Bank (NSE)
    "TATAMOTORS": 945.00, # Tata Motors (NSE)
    "SUNPHARMA": 1680.00, # Sun Pharma (NSE)
}

# ─────────────────────────────────────────────
#  PORTFOLIO — stores user's stocks
#  Format: { "AAPL": {"quantity": 10, "buy_price": 150.0} }
# ─────────────────────────────────────────────
portfolio = {}


# ─────────────────────────────────────────────
#  DISPLAY AVAILABLE STOCKS
# ─────────────────────────────────────────────
def show_available_stocks():
    print("\n" + "=" * 55)
    print("       📈 Available Stocks & Current Prices")
    print("=" * 55)
    print(f"  {'Symbol':<14} {'Company':<22} {'Price':>10}")
    print("-" * 55)

    companies = {
        "AAPL": "Apple Inc.",
        "TSLA": "Tesla Inc.",
        "GOOGL": "Alphabet (Google)",
        "MSFT": "Microsoft Corp.",
        "AMZN": "Amazon.com Inc.",
        "META": "Meta Platforms",
        "NFLX": "Netflix Inc.",
        "NVDA": "NVIDIA Corp.",
        "RELIANCE": "Reliance Industries",
        "TCS": "Tata Consultancy Svcs",
        "INFY": "Infosys Ltd.",
        "WIPRO": "Wipro Ltd.",
        "HDFCBANK": "HDFC Bank Ltd.",
        "TATAMOTORS": "Tata Motors Ltd.",
        "SUNPHARMA": "Sun Pharma Ltd.",
    }

    for symbol, price in STOCK_PRICES.items():
        name = companies.get(symbol, symbol)
        print(f"  {symbol:<14} {name:<22} {price:>10.2f}")
    print("=" * 55)


# ─────────────────────────────────────────────
#  ADD STOCK TO PORTFOLIO
# ─────────────────────────────────────────────
def add_stock():
    print("\n── Add Stock ──────────────────────────────────")
    show_available_stocks()

    symbol = input("\n  Enter Stock Symbol (e.g. AAPL): ").strip().upper()

    if symbol not in STOCK_PRICES:
        print(f"  ⚠️  '{symbol}' not found in our stock list!")
        return

    try:
        quantity = int(input(f"  Enter Quantity of {symbol}: ").strip())
        if quantity <= 0:
            print("  ⚠️  Quantity must be greater than 0!")
            return
    except ValueError:
        print("  ⚠️  Invalid quantity. Please enter a number.")
        return

    try:
        buy_price = float(input(f"  Enter Buy Price per share of {symbol}: ").strip())
        if buy_price <= 0:
            print("  ⚠️  Buy price must be greater than 0!")
            return
    except ValueError:
        print("  ⚠️  Invalid price. Please enter a number.")
        return

    if symbol in portfolio:
        # Update existing stock
        old_qty = portfolio[symbol]["quantity"]
        old_buy = portfolio[symbol]["buy_price"]
        # Average buy price
        total_qty = old_qty + quantity
        avg_price = ((old_qty * old_buy) + (quantity * buy_price)) / total_qty
        portfolio[symbol]["quantity"] = total_qty
        portfolio[symbol]["buy_price"] = round(avg_price, 2)
        print(f"\n  ✅ Updated {symbol} — Total Qty: {total_qty}, Avg Buy Price: {avg_price:.2f}")
    else:
        portfolio[symbol] = {
            "quantity": quantity,
            "buy_price": buy_price
        }
        print(f"\n  ✅ Added {symbol} — Qty: {quantity} @ Buy Price: {buy_price:.2f}")


# ─────────────────────────────────────────────
#  REMOVE STOCK FROM PORTFOLIO
# ─────────────────────────────────────────────
def remove_stock():
    if not portfolio:
        print("\n  ⚠️  Your portfolio is empty!")
        return

    print("\n── Remove Stock ────────────────────────────────")
    print("  Current stocks:", ", ".join(portfolio.keys()))
    symbol = input("  Enter Stock Symbol to remove: ").strip().upper()

    if symbol not in portfolio:
        print(f"  ⚠️  '{symbol}' is not in your portfolio!")
        return

    del portfolio[symbol]
    print(f"  ✅ '{symbol}' removed from portfolio.")


# ─────────────────────────────────────────────
#  DISPLAY PORTFOLIO TABLE
# ─────────────────────────────────────────────
def display_portfolio():
    if not portfolio:
        print("\n  ⚠️  Your portfolio is empty! Add stocks first.")
        return

    print("\n" + "=" * 85)
    print("                        📊 YOUR STOCK PORTFOLIO")
    print("=" * 85)
    print(f"  {'Symbol':<12} {'Qty':>6} {'Buy Price':>12} {'Curr Price':>12} "
          f"{'Invested':>12} {'Curr Value':>12} {'P/L':>10} {'%Share':>8}")
    print("-" * 85)

    total_invested = 0
    total_current  = 0
    rows = []

    for symbol, data in portfolio.items():
        qty        = data["quantity"]
        buy_price  = data["buy_price"]
        curr_price = STOCK_PRICES.get(symbol, buy_price)

        invested   = qty * buy_price
        curr_value = qty * curr_price
        pl         = curr_value - invested

        total_invested += invested
        total_current  += curr_value

        rows.append({
            "symbol": symbol,
            "qty": qty,
            "buy_price": buy_price,
            "curr_price": curr_price,
            "invested": invested,
            "curr_value": curr_value,
            "pl": pl,
        })

    # Calculate % share and print rows
    for r in rows:
        pct    = (r["curr_value"] / total_current * 100) if total_current > 0 else 0
        pl_str = f"+{r['pl']:.2f}" if r["pl"] >= 0 else f"{r['pl']:.2f}"
        pl_sym = "🟢" if r["pl"] >= 0 else "🔴"

        print(f"  {r['symbol']:<12} {r['qty']:>6} {r['buy_price']:>12.2f} "
              f"{r['curr_price']:>12.2f} {r['invested']:>12.2f} "
              f"{r['curr_value']:>12.2f} {pl_sym}{pl_str:>9} {pct:>7.1f}%")

    print("=" * 85)

    total_pl     = total_current - total_invested
    total_pl_pct = ((total_pl / total_invested) * 100) if total_invested > 0 else 0
    pl_icon      = "🟢 PROFIT" if total_pl >= 0 else "🔴 LOSS"
    pl_sign      = "+" if total_pl >= 0 else ""

    print(f"\n  💰 Total Invested  : ₹/$ {total_invested:,.2f}")
    print(f"  📈 Current Value   : ₹/$ {total_current:,.2f}")
    print(f"  {pl_icon}           : ₹/$ {pl_sign}{total_pl:,.2f}  ({pl_sign}{total_pl_pct:.2f}%)")
    print("=" * 85)

    return rows, total_invested, total_current, total_pl, total_pl_pct


# ─────────────────────────────────────────────
#  SAVE TO .TXT FILE
# ─────────────────────────────────────────────
def save_to_txt(rows, total_invested, total_current, total_pl, total_pl_pct):
    filename = "portfolio_report.txt"
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(filename, "w") as f:
        f.write("=" * 65 + "\n")
        f.write("         STOCK PORTFOLIO REPORT — CodeAlpha Task 2\n")
        f.write(f"         Generated on: {now}\n")
        f.write("=" * 65 + "\n\n")

        f.write(f"  {'Symbol':<12} {'Qty':>6} {'Buy Price':>12} {'Curr Price':>12} "
                f"{'Invested':>12} {'Curr Value':>12} {'P/L':>12}\n")
        f.write("-" * 65 + "\n")

        for r in rows:
            pl_sign = "+" if r["pl"] >= 0 else ""
            f.write(f"  {r['symbol']:<12} {r['qty']:>6} {r['buy_price']:>12.2f} "
                    f"{r['curr_price']:>12.2f} {r['invested']:>12.2f} "
                    f"{r['curr_value']:>12.2f} {pl_sign}{r['pl']:>11.2f}\n")

        f.write("=" * 65 + "\n")
        pl_sign = "+" if total_pl >= 0 else ""
        f.write(f"\n  Total Invested : {total_invested:,.2f}\n")
        f.write(f"  Current Value  : {total_current:,.2f}\n")
        f.write(f"  Profit / Loss  : {pl_sign}{total_pl:,.2f} ({pl_sign}{total_pl_pct:.2f}%)\n")
        f.write("=" * 65 + "\n")

    print(f"\n  ✅ Report saved to '{filename}'")


# ─────────────────────────────────────────────
#  SAVE TO .CSV FILE
# ─────────────────────────────────────────────
def save_to_csv(rows, total_invested, total_current, total_pl, total_pl_pct):
    filename = "portfolio_report.csv"

    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Symbol", "Quantity", "Buy Price",
                         "Current Price", "Invested", "Current Value", "Profit/Loss"])

        for r in rows:
            writer.writerow([
                r["symbol"], r["qty"], f"{r['buy_price']:.2f}",
                f"{r['curr_price']:.2f}", f"{r['invested']:.2f}",
                f"{r['curr_value']:.2f}", f"{r['pl']:.2f}"
            ])

        writer.writerow([])
        writer.writerow(["TOTAL", "", "", "",
                         f"{total_invested:.2f}", f"{total_current:.2f}",
                         f"{total_pl:.2f}"])

    print(f"  ✅ Report saved to '{filename}'")


# ─────────────────────────────────────────────
#  SAVE PORTFOLIO (calls both)
# ─────────────────────────────────────────────
def save_portfolio():
    if not portfolio:
        print("\n  ⚠️  Portfolio is empty! Nothing to save.")
        return

    result = display_portfolio()
    if result:
        rows, ti, tc, tpl, tpl_pct = result
        print()
        save_to_txt(rows, ti, tc, tpl, tpl_pct)
        save_to_csv(rows, ti, tc, tpl, tpl_pct)


# ─────────────────────────────────────────────
#  HELP MENU
# ─────────────────────────────────────────────
def show_help():
    print("""
╔══════════════════════════════════════════════════════╗
║         📋 Stock Portfolio Tracker — Menu           ║
╠══════════════════════════════════════════════════════╣
║  1. Add Stock      — Add a stock to portfolio       ║
║  2. Remove Stock   — Remove a stock from portfolio  ║
║  3. View Portfolio — Display full portfolio table   ║
║  4. Save Report    — Save to .txt and .csv files    ║
║  5. Show Stocks    — View all available stocks      ║
║  6. Help           — Show this menu                 ║
║  7. Exit           — Quit the program               ║
╚══════════════════════════════════════════════════════╝
""")


# ─────────────────────────────────────────────
#  MAIN PROGRAM
# ─────────────────────────────────────────────
def main():
    print("=" * 55)
    print("   📈 Stock Portfolio Tracker — CodeAlpha Task 2")
    print("=" * 55)
    print("   Track your stocks, calculate profit & loss!")
    print("   Type '6' for Help Menu")
    print("=" * 55)

    while True:
        print("\n┌─ MENU ───────────────────────────────────────┐")
        print("│  1. Add Stock        4. Save Report          │")
        print("│  2. Remove Stock     5. Show Available Stocks│")
        print("│  3. View Portfolio   6. Help   7. Exit       │")
        print("└──────────────────────────────────────────────┘")

        choice = input("  Enter choice (1-7): ").strip()

        if choice == "1":
            add_stock()
        elif choice == "2":
            remove_stock()
        elif choice == "3":
            display_portfolio()
        elif choice == "4":
            save_portfolio()
        elif choice == "5":
            show_available_stocks()
        elif choice == "6":
            show_help()
        elif choice == "7":
            print("\n  👋 Thank you for using Stock Portfolio Tracker!")
            print("  Goodbye! 📈\n")
            break
        else:
            print("  ⚠️  Invalid choice! Please enter a number between 1-7.")


if __name__ == "__main__":
    main()