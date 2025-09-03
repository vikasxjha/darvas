from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import Optional
import logging
from .darvas import analyze_stock

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="Darvas Box Trading API",
    description="API for stock analysis using Darvas Box theory",
    version="1.0.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class AnalysisRequest(BaseModel):
    symbol: str
    n_up: Optional[int] = 3
    n_down: Optional[int] = 3
    volume_multiplier: Optional[float] = 1.2

class AnalysisResponse(BaseModel):
    symbol: str
    latest_price: Optional[float] = None
    price_change: Optional[float] = None
    price_change_pct: Optional[float] = None
    box_high: Optional[float] = None
    box_low: Optional[float] = None
    signal: Optional[str] = None
    volume: Optional[int] = None
    status: str
    error: Optional[str] = None


@app.get("/")
async def root():
    """Root endpoint with API information"""
    return {
        "message": "Darvas Box Trading API",
        "version": "1.0.0",
        "endpoints": {
            "/analyze": "GET - Analyze a stock symbol using Darvas Box theory",
            "/docs": "GET - API documentation",
            "/health": "GET - Health check"
        }
    }


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "message": "API is running"}


@app.get("/analyze", response_model=AnalysisResponse)
async def analyze_stock_endpoint(
    symbol: str = Query(..., description="Stock symbol to analyze (e.g., AAPL, RELIANCE.NS)"),
    n_up: int = Query(3, description="Number of consecutive bars for box high confirmation"),
    n_down: int = Query(3, description="Number of consecutive bars for box low confirmation"),
    volume_multiplier: float = Query(1.2, description="Volume multiplier for buy signal confirmation")
):
    """
    Analyze a stock using Darvas Box theory and return trading recommendation.
    
    - **symbol**: Stock ticker symbol (e.g., 'AAPL', 'RELIANCE.NS')
    - **n_up**: Number of bars to confirm box high (default: 3)
    - **n_down**: Number of bars to confirm box low (default: 3)
    - **volume_multiplier**: Volume threshold for buy signals (default: 1.2)
    
    Returns:
    - Current stock price and price change
    - Latest Darvas Box levels (high and low)
    - Trading signal: BUY, SELL, or IGNORE
    - Volume information
    """
    try:
        logger.info(f"Analyzing stock: {symbol}")
        
        # Validate inputs
        if not symbol or not symbol.strip():
            raise HTTPException(status_code=400, detail="Symbol is required")
        
        if n_up < 1 or n_down < 1:
            raise HTTPException(status_code=400, detail="n_up and n_down must be positive integers")
        
        if volume_multiplier < 0:
            raise HTTPException(status_code=400, detail="volume_multiplier must be non-negative")
        
        # Clean symbol
        symbol = symbol.strip().upper()
        
        # Perform analysis
        result = analyze_stock(
            symbol=symbol,
            n_up=n_up,
            n_down=n_down,
            volume_multiplier=volume_multiplier
        )
        
        # Check if analysis was successful
        if result.get("status") == "error":
            raise HTTPException(
                status_code=404, 
                detail=f"Unable to analyze stock {symbol}: {result.get('error', 'Unknown error')}"
            )
        
        return AnalysisResponse(**result)
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Unexpected error analyzing {symbol}: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


@app.post("/analyze", response_model=AnalysisResponse)
async def analyze_stock_post(request: AnalysisRequest):
    """
    Analyze a stock using Darvas Box theory (POST version).
    
    Same functionality as GET /analyze but accepts JSON body.
    """
    return await analyze_stock_endpoint(
        symbol=request.symbol,
        n_up=request.n_up,
        n_down=request.n_down,
        volume_multiplier=request.volume_multiplier
    )


@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    """Global exception handler for unhandled errors"""
    logger.error(f"Unhandled exception: {str(exc)}")
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error", "error": str(exc)}
    )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)
