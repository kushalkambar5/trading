#!/usr/bin/env python
"""
Main entry point for the Forex Correlation Hedge Trader.
"""
import sys
import run_trade_correlation_trade

if __name__ == "__main__":
    # Forward all command line arguments to the main correlation trader script
    run_trade_correlation_trade.main(sys.argv[1:])
