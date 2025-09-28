import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
from weather_api import WeatherAPI

# Configure page
st.set_page_config(
    page_title="Weather Dashboard",
    page_icon="🌤️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize API
@st.cache_resource
def get_weather_api():
    return WeatherAPI()

# Define cities (same as React app)
CITIES = ['New York', 'Miami', 'Chicago', 'Los Angeles', 'Dallas']

def main():
    # Sidebar
    with st.sidebar:
        st.title("🌤️ City Weather")
        st.markdown("---")
        
        # Navigation
        page = st.selectbox(
            "Navigate to:",
            ["Dashboard", "City Details"]
        )
        
        if page == "City Details":
            selected_city = st.selectbox("Select City:", CITIES)

    # Main content
    if page == "Dashboard":
        show_dashboard()
    else:
        show_city_details(selected_city)

def show_dashboard():
    st.title("🌤️ Weather Dashboard")
    
    # Fetch weather data
    with st.spinner("Fetching weather data..."):
        weather_api = get_weather_api()
        weather_data = weather_api.get_multiple_cities_weather(CITIES)
    
    if not weather_data:
        st.error("Failed to fetch weather data. Please check your API key.")
        return
    
    # Convert to DataFrame
    df = pd.DataFrame(weather_data)
    
    # Display cities list
    st.subheader("📍 Cities Overview")
    
    # Create columns for city cards
    cols = st.columns(len(CITIES))
    for i, city_data in enumerate(weather_data):
        with cols[i]:
            st.metric(
                label=f"{city_data['name']}",
                value=f"{city_data['temp']:.1f}°C",
                delta=f"Feels like {city_data['feels_like']:.1f}°C"
            )
            st.caption(f"{city_data['description'].title()}")
    
    # Charts section
    st.markdown("---")
    
    # Temperature Bar Chart
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("🌡️ Temperature Comparison")
        fig_bar = px.bar(
            df, 
            x='name', 
            y='temp',
            title="Temperature by City",
            color='temp',
            color_continuous_scale='RdYlBu_r'
        )
        fig_bar.update_layout(
            xaxis_title="City",
            yaxis_title="Temperature (°C)",
            showlegend=False
        )
        st.plotly_chart(fig_bar, use_container_width=True)
    
    with col2:
        st.subheader("💧 Humidity Distribution")
        fig_pie = px.pie(
            df, 
            values='humidity', 
            names='name',
            title="Humidity Distribution Across Cities"
        )
        st.plotly_chart(fig_pie, use_container_width=True)
    
    # Additional charts
    st.markdown("---")
    col3, col4 = st.columns(2)
    
    with col3:
        st.subheader("💨 Wind Speed")
        fig_wind = px.scatter(
            df,
            x='name',
            y='wind_speed',
            size='wind_speed',
            color='wind_speed',
            title="Wind Speed by City",
            color_continuous_scale='Blues'
        )
        fig_wind.update_layout(
            xaxis_title="City",
            yaxis_title="Wind Speed (m/s)"
        )
        st.plotly_chart(fig_wind, use_container_width=True)
    
    with col4:
        st.subheader("🌡️ Temperature vs Humidity")
        fig_scatter = px.scatter(
            df,
            x='temp',
            y='humidity',
            text='name',
            title="Temperature vs Humidity",
            color='feels_like',
            size='wind_speed'
        )
        fig_scatter.update_traces(textposition="top center")
        st.plotly_chart(fig_scatter, use_container_width=True)
    
    # Data table
    st.markdown("---")
    st.subheader("📊 Detailed Weather Data")
    st.dataframe(
        df[['name', 'temp', 'feels_like', 'humidity', 'wind_speed', 'description']],
        use_container_width=True
    )

def show_city_details(city_name):
    st.title(f"🌤️ {city_name} Weather Details")
    
    # Fetch specific city data
    with st.spinner(f"Fetching detailed weather for {city_name}..."):
        weather_api = get_weather_api()
        city_data = weather_api.get_weather(city_name)
    
    if not city_data:
        st.error(f"Failed to fetch weather data for {city_name}")
        return
    
    # Display main metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            "🌡️ Temperature", 
            f"{city_data['main']['temp']:.1f}°C",
            f"Feels like {city_data['main']['feels_like']:.1f}°C"
        )
    
    with col2:
        st.metric(
            "💧 Humidity", 
            f"{city_data['main']['humidity']}%"
        )
    
    with col3:
        st.metric(
            "💨 Wind Speed", 
            f"{city_data['wind']['speed']} m/s"
        )
    
    with col4:
        st.metric(
            "🏭 Pressure", 
            f"{city_data['main']['pressure']} hPa"
        )
    
    # Weather description and additional info
    st.markdown("---")
    col5, col6 = st.columns(2)
    
    with col5:
        st.subheader("☀️ Current Conditions")
        st.write(f"**Weather:** {city_data['weather'][0]['description'].title()}")
        st.write(f"**Country:** {city_data['sys']['country']}")
        if 'visibility' in city_data:
            st.write(f"**Visibility:** {city_data['visibility']/1000:.1f} km")
    
    with col6:
        st.subheader("📈 Temperature Range")
        # Create a gauge chart for temperature
        fig_gauge = go.Figure(go.Indicator(
            mode = "gauge+number+delta",
            value = city_data['main']['temp'],
            domain = {'x': [0, 1], 'y': [0, 1]},
            title = {'text': "Temperature (°C)"},
            delta = {'reference': city_data['main']['feels_like']},
            gauge = {
                'axis': {'range': [None, 50]},
                'bar': {'color': "darkblue"},
                'steps': [
                    {'range': [0, 10], 'color': "lightgray"},
                    {'range': [10, 25], 'color': "gray"},
                    {'range': [25, 50], 'color': "lightcoral"}
                ],
                'threshold': {
                    'line': {'color': "red", 'width': 4},
                    'thickness': 0.75,
                    'value': city_data['main']['feels_like']
                }
            }
        ))
        fig_gauge.update_layout(height=300)
        st.plotly_chart(fig_gauge, use_container_width=True)

if __name__ == "__main__":
    main()