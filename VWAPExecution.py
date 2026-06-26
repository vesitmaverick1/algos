import pandas as pd
import numpy as np
from datetime import datetime, time

class VWAPExecutionAlgo:
    def __init__(self, target_total_quantity: int):
        self.target_total_quantity = target_total_quantity
        self.cumulative_pv = 0.0
        self.cumulative_volume = 0
        self.vwap = 0.0
        
    def update_market_data(self, price: float, volume: int) -> float:
        """
        Updates the running intraday VWAP with new tick/bar data.
        """
        if volume <= 0:
            return self.vwap
            
        # Calculate Price * Volume for the current interval
        current_pv = price * volume
        
        # Accumulate metrics
        self.cumulative_pv += current_pv
        self.cumulative_volume += volume
        
        # Calculate current benchmark VWAP
        self.vwap = self.cumulative_pv / self.cumulative_volume
        return self.vwap

    def get_execution_slice(self, current_time: time, historical_volume_profile: pd.Series) -> int:
        """
        Basic execution schedule logic: Determines how many shares to buy/sell 
        in the current interval based on a historical volume distribution curve.
        """
        # Get the percentage of daily volume historically traded in this specific minute
        time_str = current_time.strftime('%H:%M')
        volume_pct = historical_volume_profile.get(time_str, 0.0)
        
        # Calculate target slice size for this interval
        slice_quantity = int(self.target_total_quantity * volume_pct)
        return slice_quantity

# ==========================================
# Example Usage & Backtesting Simulation
# ==========================================

# 1. Simulate a historical volume profile (The standard "U-Shape" intraday curve)
# Market open (09:30) and close (16:00) have high volume; mid-day has low volume.
times = [f"{h:02d}:{m:02d}" for h in range(9, 16) for m in range(60) if not (h == 9 and m < 30) and not (h == 15 and m > 59)]
simulated_profile = np.random.uniform(0.001, 0.002, len(times))
# Make open and close higher
simulated_profile[:30] *= 3 
simulated_profile[-30:] *= 3
simulated_profile = simulated_profile / np.sum(simulated_profile) # Normalize to sum to 1.0

volume_profile_series = pd.Series(simulated_profile, index=times)

# 2. Instantiate the algorithm for a 100,000 share order
algo = VWAPExecutionAlgo(target_total_quantity=100000)

# 3. Simulate streaming live market data at 09:31 AM
current_market_price = 150.50
current_market_volume = 1200
current_timestamp = time(9, 31)

# Update running benchmark
current_vwap = algo.update_market_data(price=current_market_price, volume=current_market_volume)
# Determine how many shares the order routing system should execute right now
shares_to_execute = algo.get_execution_slice(current_timestamp, volume_profile_series)

print(f"Current Benchmark VWAP: ${current_vwap:.2f}")
print(f"Target Order Execution Size for {current_timestamp}: {shares_to_execute} shares")
