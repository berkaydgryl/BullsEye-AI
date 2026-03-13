import pandas as pd
import numpy as np

try:
    from prophet import Prophet
    PROPHET_AVAILABLE = True
except (ImportError, RuntimeError):
    PROPHET_AVAILABLE = False
    from sklearn.linear_model import LinearRegression

class PredictionModel:
    """
    BullsEye AI - Prediction Model
    Uses Facebook Prophet for time-series forecasting.
    Falls back to Linear Regression if Prophet is incompatible (e.g., Python 3.14).
    """
    
    @staticmethod
    def generate_forecast(df, periods=7):
        """
        Generates a price forecast for the next 'periods' days.
        Returns: (forecast_df, simulations_array)
        """
        if PROPHET_AVAILABLE:
            forecast, model = PredictionModel._forecast_prophet(df, periods)
            return forecast, None # prophet doesn't provide simulations in this way
        else:
            return PredictionModel._forecast_fallback(df, periods)

    @staticmethod
    def _forecast_prophet(df, periods):
        # Prophet requires 'ds' (datestamp) and 'y' (value) columns
        prophet_df = df[['Date', 'Close']].copy()
        prophet_df.columns = ['ds', 'y']
        
        if prophet_df['ds'].dt.tz is not None:
            prophet_df['ds'] = prophet_df['ds'].dt.tz_localize(None)

        model = Prophet(
            daily_seasonality=False,
            weekly_seasonality=True,
            yearly_seasonality=True,
            changepoint_prior_scale=0.05
        )
        model.fit(prophet_df)
        future = model.make_future_dataframe(periods=periods)
        forecast = model.predict(future)
        return forecast, model

    @staticmethod
    def _forecast_fallback(df, periods):
        """
        Monte Carlo Simulation (Geometric Brownian Motion) fallback.
        Simulates 100 possible future price paths based on 30-day volatility.
        """
        # Prep data
        df_copy = df[['Date', 'Close']].copy()
        df_copy['ds'] = pd.to_datetime(df_copy['Date']).dt.tz_localize(None)
        
        # Calculate daily returns for volatility (Last 30 days)
        recent_df = df_copy.tail(31).copy()
        recent_df['returns'] = recent_df['Close'].pct_change()
        
        mu = recent_df['returns'].mean()
        sigma = recent_df['returns'].std()
        
        if np.isnan(sigma) or sigma == 0:
            sigma = 0.01 # Default small volatility
            
        last_price = df_copy['Close'].iloc[-1]
        num_simulations = 100
        
        # Simulation matrix: [periods+1, num_simulations]
        # periods+1 because we start at last_price to avoid gaps
        simulations = np.zeros((periods + 1, num_simulations))
        simulations[0] = last_price
        
        for t in range(1, periods + 1):
            # GBM Formula: St = St-1 * exp((mu - 0.5 * sigma^2)*dt + sigma * sqrt(dt) * Z)
            # dt is 1 day here
            random_shocks = np.random.normal(0, 1, num_simulations)
            drift = (mu - 0.5 * sigma**2)
            diffusion = sigma * random_shocks
            simulations[t] = simulations[t-1] * np.exp(drift + diffusion)

        # Create future dates
        last_date = df_copy['ds'].iloc[-1]
        future_dates = pd.date_range(start=last_date, periods=periods + 1)
        
        # Mean path for the trend line
        mean_path = np.mean(simulations, axis=1)
        
        # Confidence intervals (for app.py compatibility)
        lower_bound = np.percentile(simulations, 5, axis=1)
        upper_bound = np.percentile(simulations, 95, axis=1)
        
        # Build forecast dataframe
        # We only return the 'future' part to app.py
        forecast = pd.DataFrame({
            'ds': future_dates,
            'yhat': mean_path,
            'yhat_lower': lower_bound,
            'yhat_upper': upper_bound
        })
        
        return forecast, simulations

    @staticmethod
    def get_forecast_direction(forecast):
        """
        Determines the overall direction of the forecast.
        """
        if forecast is None or forecast.empty:
            return "Unknown"
            
        last_actual = forecast['yhat'].iloc[-(8)] 
        last_forecast = forecast['yhat'].iloc[-1]
        
        change = (last_forecast - last_actual) / last_actual * 100
        
        if change > 1.0:
            return "Bullish (Yükseliş)"
        elif change < -1.0:
            return "Bearish (Düşüş)"
        else:
            return "Neutral (Yatay)"
