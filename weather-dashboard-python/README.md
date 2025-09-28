# Weather Dashboard - Python/Streamlit Version

A Python implementation of the weather dashboard using Streamlit, replicating the functionality of the original React application.

## Features

- **Interactive Dashboard**: Real-time weather data for 5 major US cities
- **Data Visualization**: Multiple chart types including bar charts, pie charts, scatter plots, and gauge charts
- **City Details**: Detailed view for individual cities with comprehensive weather information
- **Responsive Design**: Clean, modern interface with sidebar navigation
- **Real-time API Integration**: Fetches live data from OpenWeatherMap API

## Tech Stack

- **Python 3.8+**
- **Streamlit** - Web framework for data applications
- **Plotly** - Interactive data visualization
- **Pandas** - Data manipulation and analysis
- **Requests** - HTTP library for API calls
- **Python-dotenv** - Environment variable management

## Installation

1. Download or clone the project files
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Set up your environment variables:
   - Copy the `.env` file and update with your OpenWeatherMap API key
   - Get a free API key from [OpenWeatherMap](https://openweathermap.org/api)

## Running the Application

```bash
streamlit run app.py
```

The application will open in your browser at `http://localhost:8501`

## Project Structure

```
weather-dashboard-python/
├── app.py              # Main Streamlit application
├── weather_api.py      # Weather API integration
├── requirements.txt    # Python dependencies
├── .env               # Environment variables
└── README.md          # Project documentation
```

## Features Comparison with React Version

| Feature | React Version | Python Version |
|---------|---------------|----------------|
| Dashboard View | ✅ | ✅ |
| City Details | ✅ | ✅ |
| Temperature Chart | ✅ | ✅ |
| Humidity Chart | ✅ | ✅ |
| Navigation | React Router | Streamlit Sidebar |
| API Integration | Fetch API | Requests |
| Charts | Recharts | Plotly |
| Styling | Custom CSS | Streamlit Themes |

## Additional Features in Python Version

- **Gauge Charts**: Temperature gauge visualization
- **Scatter Plots**: Temperature vs Humidity analysis
- **Enhanced Metrics**: Real-time metric cards with deltas
- **Data Table**: Sortable and filterable data table
- **Error Handling**: Comprehensive error handling for API failures
- **Caching**: Streamlit caching for improved performance

## API Usage

The application uses the same OpenWeatherMap API as the React version, fetching data for:
- New York
- Miami  
- Chicago
- Los Angeles
- Dallas

## Deployment

This Streamlit app can be easily deployed to:
- Streamlit Cloud (free)
- Heroku
- AWS/GCP/Azure
- Local server

## Development

To extend the application:
1. Add new cities to the `CITIES` list in `app.py`
2. Create new chart types using Plotly
3. Add new pages using Streamlit's multipage functionality
4. Enhance the API integration in `weather_api.py`