# 📈 Darvas Box Trading System

A modern, full-stack web application that implements the legendary **Darvas Box Theory** for stock analysis and trading recommendations. Built with React, FastAPI, and cutting-edge financial data APIs.

![Darvas Box Trading System](https://img.shields.io/badge/Trading-Darvas%20Box-blue) ![FastAPI](https://img.shields.io/badge/FastAPI-0.104.1-009688) ![React](https://img.shields.io/badge/React-18-61dafb) ![TypeScript](https://img.shields.io/badge/TypeScript-5-3178c6) ![TailwindCSS](https://img.shields.io/badge/TailwindCSS-3.3.0-38bdf8)

## 🎯 What is the Darvas Box Theory?

The Darvas Box Theory was developed by **Nicolas Darvas**, a ballroom dancer who made over $2 million in the stock market in the 1950s. The theory identifies stocks that are:

- 📊 Breaking out of consolidation patterns (boxes)
- 📈 Showing strong upward momentum
- 🔊 Backed by increasing volume

### How It Works

1. **Box Formation**: Identify stocks trading within defined high and low ranges
2. **Breakout Detection**: Monitor for price breaks above the box high with volume confirmation
3. **Signal Generation**: Generate BUY, SELL, or IGNORE recommendations based on breakout patterns

## ✨ Features

### 🎪 Frontend (React + TypeScript + Tailwind CSS)
- **Modern UI**: Clean, responsive design with Tailwind CSS
- **Real-time Analysis**: Instant stock analysis with loading states
- **Advanced Settings**: Customizable parameters for box detection
- **Error Handling**: Comprehensive error messages and validation
- **Interactive Alerts**: Browser notifications for analysis results
- **Mobile Responsive**: Works seamlessly on all devices

### 🚀 Backend (FastAPI + Python)
- **Fast API**: High-performance async API with automatic documentation
- **Real-time Data**: Integration with Yahoo Finance (yfinance)
- **Advanced Analytics**: Sophisticated Darvas Box algorithm implementation
- **CORS Support**: Cross-origin resource sharing for frontend integration
- **Error Handling**: Robust exception handling and logging
- **OpenAPI Docs**: Auto-generated API documentation

### 📊 Analysis Engine
- **Multi-timeframe Analysis**: 6-month historical data analysis
- **Volume Confirmation**: Volume-based signal validation
- **Indian Market Support**: Automatic .NS suffix for Indian stocks
- **Configurable Parameters**: Adjustable box confirmation periods
- **Signal Classification**: Clear BUY/SELL/IGNORE recommendations

## 🛠️ Technology Stack

### Frontend
```json
{
  "framework": "Next.js 14",
  "language": "TypeScript 5",
  "styling": "Tailwind CSS 3.3.0",
  "icons": "Lucide React",
  "build": "Turbopack"
}
```

### Backend
```python
{
    "framework": "FastAPI 0.104.1",
    "language": "Python 3.11",
    "data_source": "yfinance 0.2.65",
    "analytics": "pandas 2.1.4 + numpy 1.24.4",
    "validation": "pydantic 2.5.0",
    "server": "uvicorn"
}
```

## 🚀 Quick Start

### Prerequisites
- **Python 3.11+**
- **Node.js 18+**
- **npm or yarn**

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/darvas-box-trading.git
cd darvas-box-trading
```

### 2. Backend Setup
```bash
# Navigate to backend directory
cd backend

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Start the backend server
python3 run.py
```

The backend API will be available at `http://localhost:8000`

### 3. Frontend Setup
```bash
# Navigate to frontend directory (in a new terminal)
cd frontend

# Install dependencies
npm install

# Start the development server
npm run dev
```

The frontend will be available at `http://localhost:3000`

## 📖 API Documentation

### Endpoints

#### `GET /` - API Information
Returns basic API information and available endpoints.

#### `GET /health` - Health Check
```json
{
  "status": "healthy",
  "message": "API is running"
}
```

#### `GET /analyze` - Stock Analysis
Analyzes a stock using Darvas Box theory.

**Parameters:**
- `symbol` (required): Stock symbol (e.g., "AAPL", "RELIANCE")
- `n_up` (optional): Box high confirmation bars (default: 3)
- `n_down` (optional): Box low confirmation bars (default: 3)
- `volume_multiplier` (optional): Volume threshold multiplier (default: 1.2)

**Example Request:**
```bash
curl "http://localhost:8000/analyze?symbol=AAPL&n_up=3&n_down=3&volume_multiplier=1.2"
```

**Example Response:**
```json
{
  "symbol": "AAPL",
  "latest_price": 175.43,
  "price_change": 2.15,
  "price_change_pct": 1.24,
  "box_high": 180.50,
  "box_low": 170.25,
  "signal": "BUY",
  "volume": 45678900,
  "status": "success"
}
```

### Interactive API Documentation
Visit `http://localhost:8000/docs` for interactive Swagger UI documentation.

## 💡 Usage Examples

### Analyzing US Stocks
```bash
# Apple Inc.
curl "http://localhost:8000/analyze?symbol=AAPL"

# Microsoft Corporation
curl "http://localhost:8000/analyze?symbol=MSFT"

# Tesla Inc.
curl "http://localhost:8000/analyze?symbol=TSLA"
```

### Analyzing Indian Stocks
```bash
# Reliance Industries (automatically adds .NS)
curl "http://localhost:8000/analyze?symbol=RELIANCE"

# Tata Consultancy Services
curl "http://localhost:8000/analyze?symbol=TCS"

# ITC Limited
curl "http://localhost:8000/analyze?symbol=ITC"
```

### Custom Parameters
```bash
# More sensitive analysis (shorter confirmation periods)
curl "http://localhost:8000/analyze?symbol=AAPL&n_up=2&n_down=2"

# Higher volume threshold
curl "http://localhost:8000/analyze?symbol=AAPL&volume_multiplier=1.5"
```

## 🐳 Docker Support

### Using Docker Compose
```bash
# Build and run both services
docker-compose up --build

# Run in background
docker-compose up -d
```

### Individual Docker Commands
```bash
# Backend
cd backend
docker build -t darvas-backend .
docker run -p 8000:8000 darvas-backend

# Frontend
cd frontend
docker build -t darvas-frontend .
docker run -p 3000:3000 darvas-frontend
```

## 🔧 Configuration

### Backend Configuration
Edit `backend/app/main.py` to modify:
- CORS origins
- API rate limiting
- Logging levels
- Default parameters

### Frontend Configuration
Edit `frontend/src/components/StockAnalyzer.tsx` to modify:
- API endpoint URLs
- Default form values
- UI components
- Error handling

## 📊 Understanding the Signals

### 🟢 BUY Signal
- Price breaks **above** the Darvas Box high
- Volume is **above** the specified multiplier threshold
- Indicates potential upward momentum

### 🔴 SELL Signal
- Price breaks **below** the Darvas Box low
- Indicates potential downward pressure
- Consider risk management

### ⚪ IGNORE Signal
- Price remains **within** the Darvas Box range
- No clear breakout pattern detected
- Wait for better opportunities

## 📁 Project Structure

```
darvas-box-trading/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py              # FastAPI application
│   │   ├── darvas.py            # Darvas Box algorithm
│   │   └── darvas_fixed.py      # Fixed version with yfinance handling
│   ├── requirements.txt         # Python dependencies
│   ├── run.py                   # Server startup script
│   └── Dockerfile               # Backend Docker configuration
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   └── StockAnalyzer.tsx # Main React component
│   │   ├── pages/
│   │   │   ├── _app.tsx         # Next.js app configuration
│   │   │   └── index.tsx        # Homepage
│   │   └── styles/
│   │       └── globals.css      # Global styles
│   ├── package.json             # Node.js dependencies
│   ├── next.config.js           # Next.js configuration
│   ├── tailwind.config.js       # Tailwind CSS configuration
│   └── Dockerfile               # Frontend Docker configuration
├── docker-compose.yml           # Multi-container orchestration
└── README.md                    # This file
```

## 🧪 Testing

### Backend Testing
```bash
cd backend

# Test the API health
curl http://localhost:8000/health

# Test stock analysis
curl "http://localhost:8000/analyze?symbol=AAPL"

# View API documentation
open http://localhost:8000/docs
```

### Frontend Testing
1. Open `http://localhost:3000`
2. Enter a stock symbol (e.g., "AAPL")
3. Click "Analyze Stock"
4. Verify the alert shows: "Analysis completed for AAPL: [SIGNAL]"

## 🛡️ Error Handling

### Common Issues

#### "Failed to fetch" Error
- **Cause**: Backend server not running or wrong port
- **Solution**: Ensure backend is running on `http://localhost:8000`

#### "No data found" Error
- **Cause**: Invalid stock symbol or delisted stock
- **Solution**: Verify the stock symbol exists and is actively traded

#### Module Import Errors
- **Cause**: Python path issues
- **Solution**: Use `python3 run.py` instead of direct uvicorn commands

## 🚀 Performance Optimization

### Backend Optimizations
- **Async Operations**: All API endpoints use async/await
- **Efficient Data Processing**: Pandas vectorized operations
- **Memory Management**: Proper data cleanup after analysis
- **Caching**: Consider implementing Redis for frequent requests

### Frontend Optimizations
- **Code Splitting**: Next.js automatic code splitting
- **Image Optimization**: Next.js built-in image optimization
- **Bundle Analysis**: Use `npm run build` to analyze bundle size

## 🤝 Contributing

1. **Fork** the repository
2. **Create** a feature branch (`git checkout -b feature/amazing-feature`)
3. **Commit** your changes (`git commit -m 'Add amazing feature'`)
4. **Push** to the branch (`git push origin feature/amazing-feature`)
5. **Open** a Pull Request

### Development Guidelines
- Follow **PEP 8** for Python code
- Use **TypeScript** for all frontend code
- Add **tests** for new features
- Update **documentation** for API changes

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **Nicolas Darvas** - Original creator of the Darvas Box Theory
- **Yahoo Finance** - Financial data provider
- **FastAPI** - Modern, fast web framework for building APIs
- **React Team** - Amazing frontend framework
- **Tailwind CSS** - Utility-first CSS framework

## 📞 Support

If you encounter any issues or have questions:

1. Check the [GitHub Issues](https://github.com/yourusername/darvas-box-trading/issues)
2. Create a new issue with detailed information
3. Include error messages and steps to reproduce

## 🎉 What's Next?

### Planned Features
- [ ] **Real-time Updates**: WebSocket integration for live price updates
- [ ] **Historical Backtesting**: Test strategies against historical data
- [ ] **Portfolio Management**: Track multiple stocks and positions
- [ ] **Advanced Charts**: Interactive price and volume charts
- [ ] **Mobile App**: React Native mobile application
- [ ] **Email Alerts**: Automated email notifications for signals
- [ ] **Database Integration**: Store analysis history and user preferences

---

**Made with ❤️ for traders who believe in systematic approaches to the market.**

*Disclaimer: This tool is for educational purposes only. Always do your own research and consider consulting with a financial advisor before making investment decisions.*

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the backend**:
   ```bash
   uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
   ```

#### Frontend Setup

1. **Navigate to frontend directory**:
   ```bash
   cd frontend
   ```

2. **Install dependencies**:
   ```bash
   npm install
   # or
   yarn install
   ```

3. **Run the development server**:
   ```bash
   npm run dev
   # or
   yarn dev
   ```

## API Endpoints

### GET /analyze
Analyze a stock using Darvas Box theory.

**Parameters**:
- `symbol` (required): Stock ticker symbol (e.g., 'AAPL', 'RELIANCE.NS')
- `n_up` (optional, default=3): Number of bars to confirm box high
- `n_down` (optional, default=3): Number of bars to confirm box low
- `volume_multiplier` (optional, default=1.2): Volume threshold for buy signals

**Example**:
```bash
curl "http://localhost:8000/analyze?symbol=AAPL&n_up=3&n_down=3&volume_multiplier=1.2"
```

**Response**:
```json
{
  "symbol": "AAPL",
  "latest_price": 175.50,
  "price_change": 2.30,
  "price_change_pct": 1.33,
  "box_high": 180.00,
  "box_low": 170.00,
  "signal": "BUY",
  "volume": 45000000,
  "status": "success"
}
```

### Other Endpoints
- `GET /`: API information
- `GET /health`: Health check
- `GET /docs`: Interactive API documentation (Swagger UI)

## Usage

1. **Enter Stock Symbol**: Type any stock symbol (e.g., AAPL, MSFT, RELIANCE)
   - For Indian stocks, just enter the symbol (e.g., RELIANCE) - .NS will be added automatically

2. **Configure Settings** (Optional):
   - **N Up**: Number of consecutive bars to confirm box high (default: 3)
   - **N Down**: Number of consecutive bars to confirm box low (default: 3)
   - **Volume Multiplier**: Volume threshold for buy signal confirmation (default: 1.2)

3. **Get Results**:
   - Current stock price and daily change
   - Darvas Box levels (high and low)
   - Trading signal with explanation
   - Volume information

## Supported Stock Exchanges

- **US Markets**: NASDAQ, NYSE (e.g., AAPL, MSFT, GOOGL)
- **Indian Markets**: NSE, BSE (e.g., RELIANCE.NS, TCS.NS)
- **Other Markets**: Most major global exchanges supported by Yahoo Finance

## Configuration

### Advanced Settings

You can customize the Darvas Box analysis by adjusting these parameters:

- **N Up/Down**: Higher values require more confirmation but reduce false signals
- **Volume Multiplier**: Higher values require stronger volume confirmation for buy signals

### Environment Variables

#### Backend
- `PYTHONPATH`: Set to `/app` for proper module imports
- `PORT`: API server port (default: 8000)

#### Frontend
- `NODE_ENV`: Environment mode (development/production)
- `PORT`: Frontend server port (default: 3000)

## Testing

### Manual Testing

1. **Test with popular stocks**:
   - US: AAPL, MSFT, GOOGL, TSLA
   - Indian: RELIANCE, TCS, INFY, HDFC

2. **Test edge cases**:
   - Invalid symbols
   - Stocks with insufficient data
   - Different parameter combinations

### Backend Testing

```bash
cd backend
python -m pytest  # If tests are added
```

### API Testing

```bash
# Health check
curl http://localhost:8000/health

# Analyze a stock
curl "http://localhost:8000/analyze?symbol=AAPL"
```

## Troubleshooting

### Common Issues

1. **"No data found for symbol"**:
   - Check if the symbol is correct
   - Try adding market suffix (e.g., .NS for Indian stocks)
   - Ensure the stock has recent trading data

2. **Connection errors**:
   - Verify backend is running on port 8000
   - Check CORS settings if calling from different domain

3. **Docker issues**:
   - Ensure Docker daemon is running
   - Try `docker-compose down` and `docker-compose up --build`

### Logs

- **Backend logs**: Check uvicorn console output
- **Frontend logs**: Check browser console and Next.js terminal
- **Docker logs**: `docker-compose logs [service_name]`

## Performance Considerations

- **Caching**: Consider implementing Redis caching for frequent queries
- **Rate Limiting**: Yahoo Finance has rate limits; implement request throttling for production
- **Data Storage**: Consider storing historical analysis results in a database

## Future Enhancements

- [ ] **Interactive Charts**: Add candlestick charts with Darvas Box overlays using Plotly or Chart.js
- [ ] **Multiple Timeframes**: Support for different timeframes (1h, 4h, daily, weekly)
- [ ] **Backtesting**: Historical performance analysis of Darvas Box signals
- [ ] **Alerts**: Email/SMS notifications for new signals
- [ ] **Portfolio Tracking**: Track multiple stocks and their signals
- [ ] **Advanced Filters**: Additional technical indicators and filters
- [ ] **Real Broker Integration**: Connect to real trading APIs
- [ ] **User Authentication**: User accounts and personalized watchlists

## Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature-name`
3. Commit changes: `git commit -am 'Add feature'`
4. Push to branch: `git push origin feature-name`
5. Submit a pull request

## License

This project is for educational purposes. The Darvas Box theory is in the public domain.

## Disclaimer

⚠️ **Important**: This tool is for educational and research purposes only. Trading signals should not be considered as financial advice. Always conduct your own research and consider consulting with a qualified financial advisor before making investment decisions. Past performance does not guarantee future results.

## Support

For issues and questions:
1. Check the troubleshooting section
2. Review API documentation at http://localhost:8000/docs
3. Open an issue on the repository

---

**Built with ❤️ using React, FastAPI, and the power of quantitative analysis.**
