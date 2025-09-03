import React, { useState } from "react";
import {
  Search,
  TrendingUp,
  TrendingDown,
  Minus,
  BarChart3,
  AlertCircle,
} from "lucide-react";

interface AnalysisResult {
  symbol: string;
  latest_price?: number;
  price_change?: number;
  price_change_pct?: number;
  box_high?: number;
  box_low?: number;
  signal?: string;
  volume?: number;
  status: string;
  error?: string;
}

interface StockAnalyzerProps {
  onAnalyze?: (result: AnalysisResult) => void;
}

const StockAnalyzer: React.FC<StockAnalyzerProps> = ({ onAnalyze }) => {
  const [symbol, setSymbol] = useState("");
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState<AnalysisResult | null>(null);
  const [error, setError] = useState<string>("");

  // Advanced settings
  const [showAdvanced, setShowAdvanced] = useState(false);
  const [nUp, setNUp] = useState(3);
  const [nDown, setNDown] = useState(3);
  const [volumeMultiplier, setVolumeMultiplier] = useState(1.2);

  const analyzeStock = async (e: React.FormEvent) => {
    e.preventDefault();

    if (!symbol.trim()) {
      setError("Please enter a stock symbol");
      return;
    }

    setLoading(true);
    setError("");
    setResult(null);

    try {
      const params = new URLSearchParams({
        symbol: symbol.trim().toUpperCase(),
        n_up: nUp.toString(),
        n_down: nDown.toString(),
        volume_multiplier: volumeMultiplier.toString(),
      });

      const response = await fetch(`http://localhost:8000/analyze?${params}`);

      if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.detail || "Failed to analyze stock");
      }

      const data: AnalysisResult = await response.json();
      setResult(data);

      // Show alert with analysis result
      if (data.signal) {
        alert(`Analysis completed for ${data.symbol}: ${data.signal}`);
      }

      if (onAnalyze) {
        onAnalyze(data);
      }
    } catch (err) {
      console.error("Error analyzing stock:", err);
      setError(err instanceof Error ? err.message : "Failed to analyze stock");
    } finally {
      setLoading(false);
    }
  };

  const getSignalColor = (signal: string) => {
    switch (signal) {
      case "BUY":
        return "bg-green-500 text-white";
      case "SELL":
        return "bg-red-500 text-white";
      case "IGNORE":
        return "bg-gray-500 text-white";
      default:
        return "bg-gray-300 text-gray-800";
    }
  };

  const getSignalIcon = (signal: string) => {
    switch (signal) {
      case "BUY":
        return <TrendingUp className="w-5 h-5" />;
      case "SELL":
        return <TrendingDown className="w-5 h-5" />;
      case "IGNORE":
        return <Minus className="w-5 h-5" />;
      default:
        return <BarChart3 className="w-5 h-5" />;
    }
  };

  const formatCurrency = (value: number | undefined) => {
    if (value === undefined || value === null) return "N/A";
    return value.toLocaleString("en-US", {
      minimumFractionDigits: 2,
      maximumFractionDigits: 2,
    });
  };

  const formatVolume = (volume: number | undefined) => {
    if (volume === undefined || volume === null) return "N/A";
    if (volume >= 1000000) {
      return `${(volume / 1000000).toFixed(1)}M`;
    } else if (volume >= 1000) {
      return `${(volume / 1000).toFixed(1)}K`;
    }
    return volume.toLocaleString();
  };

  return (
    <div className="w-full max-w-2xl mx-auto p-6">
      <div className="card p-6">
        <h2 className="text-2xl font-bold text-gray-900 mb-6 flex items-center gap-2">
          <BarChart3 className="w-6 h-6 text-blue-600" />
          Darvas Box Stock Analyzer
        </h2>

        <form onSubmit={analyzeStock} className="space-y-4">
          <div>
            <label
              htmlFor="symbol"
              className="block text-sm font-medium text-gray-700 mb-2"
            >
              Stock Symbol
            </label>
            <div className="relative">
              <input
                type="text"
                id="symbol"
                value={symbol}
                onChange={(e) => setSymbol(e.target.value)}
                placeholder="e.g., AAPL, RELIANCE, TCS"
                className="w-full pl-10 pr-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                disabled={loading}
              />
              <Search className="absolute left-3 top-2.5 w-4 h-4 text-gray-400" />
            </div>
            <p className="text-xs text-gray-500 mt-1">
              For Indian stocks, you can enter just the symbol (e.g., RELIANCE)
              - .NS will be added automatically
            </p>
          </div>

          {/* Advanced Settings */}
          <div>
            <button
              type="button"
              onClick={() => setShowAdvanced(!showAdvanced)}
              className="text-sm text-blue-600 hover:text-blue-800 font-medium"
            >
              {showAdvanced ? "Hide" : "Show"} Advanced Settings
            </button>
          </div>

          {showAdvanced && (
            <div className="space-y-3 p-4 bg-gray-50 rounded-lg">
              <div className="grid grid-cols-3 gap-3">
                <div>
                  <label className="block text-xs font-medium text-gray-700 mb-1">
                    N Up
                  </label>
                  <input
                    type="number"
                    value={nUp}
                    onChange={(e) => setNUp(parseInt(e.target.value) || 3)}
                    min="1"
                    max="10"
                    className="w-full px-2 py-1 text-sm border border-gray-300 rounded"
                  />
                </div>
                <div>
                  <label className="block text-xs font-medium text-gray-700 mb-1">
                    N Down
                  </label>
                  <input
                    type="number"
                    value={nDown}
                    onChange={(e) => setNDown(parseInt(e.target.value) || 3)}
                    min="1"
                    max="10"
                    className="w-full px-2 py-1 text-sm border border-gray-300 rounded"
                  />
                </div>
                <div>
                  <label className="block text-xs font-medium text-gray-700 mb-1">
                    Volume Multiplier
                  </label>
                  <input
                    type="number"
                    value={volumeMultiplier}
                    onChange={(e) =>
                      setVolumeMultiplier(parseFloat(e.target.value) || 1.2)
                    }
                    min="1"
                    max="3"
                    step="0.1"
                    className="w-full px-2 py-1 text-sm border border-gray-300 rounded"
                  />
                </div>
              </div>
            </div>
          )}

          <button
            type="submit"
            disabled={loading || !symbol.trim()}
            className="w-full btn-primary disabled:opacity-50 disabled:cursor-not-allowed flex items-center justify-center gap-2"
          >
            {loading ? (
              <>
                <div className="animate-spin rounded-full h-4 w-4 border-b-2 border-white"></div>
                Analyzing...
              </>
            ) : (
              <>
                <Search className="w-4 h-4" />
                Analyze Stock
              </>
            )}
          </button>
        </form>

        {error && (
          <div className="mt-4 p-3 bg-red-50 border border-red-200 rounded-lg flex items-center gap-2">
            <AlertCircle className="w-5 h-5 text-red-500" />
            <span className="text-sm text-red-700">{error}</span>
          </div>
        )}

        {result && result.status === "success" && (
          <div className="mt-6 space-y-4">
            <div className="border-t pt-4">
              <h3 className="text-lg font-semibold text-gray-900 mb-4">
                Analysis Result for {result.symbol}
              </h3>

              {/* Price Information */}
              <div className="grid grid-cols-2 gap-4 mb-4">
                <div className="card p-4">
                  <div className="text-sm text-gray-600">Current Price</div>
                  <div className="text-2xl font-bold text-gray-900">
                    ${formatCurrency(result.latest_price)}
                  </div>
                  {result.price_change !== undefined && (
                    <div
                      className={`text-sm flex items-center gap-1 ${
                        result.price_change >= 0
                          ? "text-green-600"
                          : "text-red-600"
                      }`}
                    >
                      {result.price_change >= 0 ? (
                        <TrendingUp className="w-3 h-3" />
                      ) : (
                        <TrendingDown className="w-3 h-3" />
                      )}
                      {result.price_change >= 0 ? "+" : ""}
                      {formatCurrency(result.price_change)} (
                      {result.price_change_pct?.toFixed(2)}%)
                    </div>
                  )}
                </div>

                <div className="card p-4">
                  <div className="text-sm text-gray-600">Volume</div>
                  <div className="text-2xl font-bold text-gray-900">
                    {formatVolume(result.volume)}
                  </div>
                </div>
              </div>

              {/* Darvas Box Information */}
              <div className="card p-4 mb-4">
                <h4 className="font-semibold text-gray-900 mb-3">
                  Darvas Box Levels
                </h4>
                <div className="grid grid-cols-2 gap-4">
                  <div>
                    <div className="text-sm text-gray-600">Box High</div>
                    <div className="text-lg font-semibold text-gray-900">
                      {result.box_high
                        ? `$${formatCurrency(result.box_high)}`
                        : "Not found"}
                    </div>
                  </div>
                  <div>
                    <div className="text-sm text-gray-600">Box Low</div>
                    <div className="text-lg font-semibold text-gray-900">
                      {result.box_low
                        ? `$${formatCurrency(result.box_low)}`
                        : "Not found"}
                    </div>
                  </div>
                </div>
              </div>

              {/* Trading Signal */}
              <div className="card p-4">
                <div className="text-sm text-gray-600 mb-2">Trading Signal</div>
                <div
                  className={`inline-flex items-center gap-2 px-4 py-2 rounded-lg font-semibold ${getSignalColor(
                    result.signal || ""
                  )}`}
                >
                  {getSignalIcon(result.signal || "")}
                  {result.signal || "Unknown"}
                </div>

                {result.signal === "BUY" && (
                  <p className="text-sm text-gray-600 mt-2">
                    Price broke above Darvas Box high with volume confirmation.
                  </p>
                )}
                {result.signal === "SELL" && (
                  <p className="text-sm text-gray-600 mt-2">
                    Price broke below Darvas Box low.
                  </p>
                )}
                {result.signal === "IGNORE" && (
                  <p className="text-sm text-gray-600 mt-2">
                    Price is within the Darvas Box range or conditions not met.
                  </p>
                )}
              </div>
            </div>
          </div>
        )}
      </div>
    </div>
  );
};

export default StockAnalyzer;
