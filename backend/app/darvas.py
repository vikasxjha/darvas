import yfinance as yf
import pandas as pd
import numpy as np
from typing import Optional, Dict, Any
import logging

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def get_stock_data(symbol: str, period: str = "6mo", interval: str = "1d") -> pd.DataFrame:
    """
    Fetch stock OHLCV data using yfinance.
    """
    original_symbol = symbol
    
    try:
        # Try multiple variations for Indian stocks
        symbols_to_try = [symbol]
        
        # Add .NS suffix for Indian stocks if not already present
        if not ('.' in symbol):
            # Check if it's likely an Indian stock
            indian_stocks = ['RELIANCE', 'TCS', 'INFY', 'HDFC', 'ICICI', 'SBI', 'ITC', 'BHARTI', 'WIPRO', 'ADANI']
            if any(stock in symbol.upper() for stock in indian_stocks):
                symbols_to_try.append(f"{symbol}.NS")
                symbols_to_try.append(f"{symbol}.BO")  # BSE alternative
        
        # Try each symbol variation
        for try_symbol in symbols_to_try:
            try:
                logger.info(f"Trying to fetch data for symbol: {try_symbol}")
                data = yf.download(try_symbol, period=period, interval=interval, progress=False)
                
                if not data.empty and len(data) > 0:
                    # Fix MultiIndex columns issue
                    if isinstance(data.columns, pd.MultiIndex):
                        data.columns = data.columns.droplevel(1)
                    
                    data.dropna(inplace=True)
                    if len(data) > 0:
                        logger.info(f"Successfully fetched {len(data)} records for {try_symbol}")
                        return data
                
            except Exception as e:
                logger.warning(f"Failed to fetch data for {try_symbol}: {str(e)}")
                continue
        
        # If all attempts failed, provide helpful error message
        raise ValueError(f"No data found for symbol {original_symbol}. Try using full symbol (e.g., 'AAPL' for Apple, 'RELIANCE.NS' for Reliance, or 'TSLA' for Tesla)")
        
    except Exception as e:
        logger.error(f"Error fetching data for {original_symbol}: {str(e)}")
        raise


def find_darvas_box(data: pd.DataFrame, n_up: int = 3, n_down: int = 3) -> tuple[Optional[float], Optional[float]]:
    """
    Identify the most recent Darvas Box from OHLCV data.
    """
    if len(data) < max(n_up, n_down) + 1:
        return None, None
    
    highs = data["High"].values  # Convert to numpy array
    lows = data["Low"].values    # Convert to numpy array

    box_high, box_low = None, None

    # Look for the most recent valid boxes
    for i in range(len(data) - max(n_up, n_down) - 1, -1, -1):
        # Check for box high
        if box_high is None and i + n_up < len(data):
            candidate_high = highs[i]
            # Check if all subsequent bars fail to break the high
            if all(highs[i+1:i+1+n_up] < candidate_high):
                box_high = candidate_high

        # Check for box low  
        if box_low is None and i + n_down < len(data):
            candidate_low = lows[i]
            # Check if all subsequent bars fail to break below the low
            if all(lows[i+1:i+1+n_down] > candidate_low):
                box_low = candidate_low

        # If we found both, we can break early
        if box_high is not None and box_low is not None:
            break

    return box_high, box_low


def generate_signal(data: pd.DataFrame, box_high: Optional[float], box_low: Optional[float], 
                   volume_multiplier: float = 1.2) -> str:
    """
    Generate BUY / SELL / IGNORE signal based on latest price & volume.
    """
    if len(data) == 0:
        return "IGNORE"
    
    # Get latest close price as scalar
    latest_close = data["Close"].iloc[-1]
    if hasattr(latest_close, 'item'):
        latest_close = latest_close.item()
    else:
        latest_close = float(latest_close)
    
    # Handle volume data safely
    latest_volume = 0
    avg_volume = 0
    
    if "Volume" in data.columns and len(data) > 0:
        vol_val = data["Volume"].iloc[-1]
        if not pd.isna(vol_val):
            latest_volume = vol_val.item() if hasattr(vol_val, 'item') else float(vol_val)
        
        # Calculate average volume
        volume_window = min(20, len(data))
        avg_vol = data["Volume"].rolling(volume_window).mean().iloc[-1]
        if not pd.isna(avg_vol):
            avg_volume = avg_vol.item() if hasattr(avg_vol, 'item') else float(avg_vol)

    # Generate signals based on Darvas Box theory
    if box_high is not None and latest_close > box_high:
        # Check volume confirmation for BUY signal
        if avg_volume > 0 and latest_volume > volume_multiplier * avg_volume:
            return "BUY"
        elif avg_volume == 0:  # If no volume data, still signal based on price
            return "BUY"
    
    if box_low is not None and latest_close < box_low:
        return "SELL"
    
    return "IGNORE"


def analyze_stock(symbol: str, n_up: int = 3, n_down: int = 3, 
                 volume_multiplier: float = 1.2) -> Dict[str, Any]:
    """
    Complete analysis: fetch data, find box, generate signal.
    """
    try:
        # Fetch stock data
        data = get_stock_data(symbol)
        
        # Find Darvas Box
        box_high, box_low = find_darvas_box(data, n_up, n_down)
        
        # Generate trading signal
        signal = generate_signal(data, box_high, box_low, volume_multiplier)
        
        # Get additional metrics - extract as scalars
        latest_close = data["Close"].iloc[-1]
        if hasattr(latest_close, 'item'):
            latest_close = latest_close.item()
        else:
            latest_close = float(latest_close)
            
        latest_volume = 0
        if "Volume" in data.columns:
            vol_val = data["Volume"].iloc[-1]
            if not pd.isna(vol_val):
                latest_volume = vol_val.item() if hasattr(vol_val, 'item') else float(vol_val)
        
        # Calculate price change
        price_change = 0
        price_change_pct = 0
        if len(data) >= 2:
            prev_close = data["Close"].iloc[-2]
            if hasattr(prev_close, 'item'):
                prev_close = prev_close.item()
            else:
                prev_close = float(prev_close)
                
            price_change = latest_close - prev_close
            price_change_pct = (price_change / prev_close) * 100

        result = {
            "symbol": symbol,
            "latest_price": round(latest_close, 2),
            "price_change": round(price_change, 2),
            "price_change_pct": round(price_change_pct, 2),
            "box_high": round(box_high, 2) if box_high is not None else None,
            "box_low": round(box_low, 2) if box_low is not None else None,
            "signal": signal,
            "volume": int(latest_volume),
            "status": "success"
        }
        
        logger.info(f"Analysis completed for {symbol}: {signal}")
        return result
        
    except Exception as e:
        logger.error(f"Error analyzing stock {symbol}: {str(e)}")
        return {
            "symbol": symbol,
            "error": str(e),
            "status": "error"
        }


if __name__ == "__main__":
    # Test with different stocks
    test_symbols = ["AAPL", "MSFT", "GOOGL", "TSLA", "TCS.NS"]
    
    for symbol in test_symbols:
        print(f"\nAnalyzing {symbol}:")
        try:
            result = analyze_stock(symbol)
            print(result)
        except Exception as e:
            print(f"Error: {e}")
