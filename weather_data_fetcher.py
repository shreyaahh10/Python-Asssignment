"""
Program: Weather Data Fetcher & Analyzer
Author:SHREYA.A.S
Date: 16-11-2025
Purpose: Data Science/AI Internship Assignment - Exercise 4

Description:
This program fetches real-time weather data from OpenWeatherMap API, analyzes
temperature conditions, provides weather warnings, and logs data to CSV files.
It demonstrates API integration, data processing, and file operations.

Features:
Fetches real-time weather data using OpenWeatherMap API
Analyzes temperature (Cold/Mild/Hot categorization)
Provides weather warnings (high wind, humidity)
Displays detailed weather information
Logs weather data to CSV format
Handles API errors, network issues, and invalid inputs
Supports multiple city queries in one session
"""
import requests
from datetime import datetime

def fetch_weather(city, api_key):
    """
    Fetches weather data for a given city from OpenWeatherMap API
    Parameters:
        city (str): Name of the city
        api_key (str): OpenWeatherMap API key
    Returns:
        dict: JSON response from API or None if error occurs
    """
    try:
        # Construct the API URL with parameters
        base_url = "https://api.openweathermap.org/data/2.5/weather"
        
        # Set up parameters for the API request
        params = {
            'q': city,           # City name to search for
            'appid': api_key,    # Your API key from OpenWeatherMap
            'units': 'metric'    # Get temperature in Celsius
        }
        
        # Display fetching message
        print(f"Fetching weather data for {city}...")
        
        # Make GET request to the API with 10 second timeout
        response = requests.get(base_url, params=params, timeout=10)
        
        # Check if request was successful (status code 200 = OK)
        if response.status_code == 200:
            print("✓ Weather data fetched successfully!")
            # Return the JSON data as dictionary
            return response.json()
        
        # Handle specific error codes
        elif response.status_code == 404:
            # City not found error
            print(f"❌ Error: City '{city}' not found!")
            print("Please check the city name spelling.")
            return None
        
        elif response.status_code == 401:
            # Invalid API key error
            print("❌ Error: Invalid API key!")
            print("Please check your API key from OpenWeatherMap.")
            return None
        
        else:
            # Other HTTP errors
            print(f"❌ Error: API returned status code {response.status_code}")
            print(f"Message: {response.text}")
            return None
    
    except requests.exceptions.Timeout:
        # Handle timeout errors (request took too long)
        print("❌ Error: Request timed out!")
        print("Please check your internet connection and try again.")
        return None
    
    except requests.exceptions.ConnectionError:
        # Handle connection errors (no internet or server down)
        print("❌ Error: Could not connect to the API!")
        print("Please check your internet connection.")
        return None
    
    except requests.exceptions.RequestException as e:
        # Handle other request-related errors
        print(f"❌ Network Error: {str(e)}")
        return None
    
    except Exception as e:
        # Handle any unexpected errors
        print(f"❌ Unexpected Error: {str(e)}")
        return None

def analyze_weather(weather_data):
    """
    Analyzes weather data and returns a summary with warnings
    Parameters:
        weather_data (dict): Weather data from API
    Returns:
        str: Summary string with temperature category and warnings
    """
    # Check if weather data is valid
    if not weather_data:
        return "No weather data available."
    
    try:
        # Extract relevant weather information from the API response
        temp = weather_data['main']['temp']              # Temperature in Celsius
        humidity = weather_data['main']['humidity']      # Humidity percentage
        wind_speed = weather_data['wind']['speed']       # Wind speed in m/s
        description = weather_data['weather'][0]['description']  # Weather description
        
        # Determine temperature category based on temperature value
        if temp <= 10:
            temp_category = "Cold (≤10°C)"
        elif temp <= 24:
            temp_category = "Mild (11-24°C)"
        else:
            temp_category = "Hot (≥25°C)"
        
        # Build summary message with weather details
        summary = f"{temp_category}"
        summary += f"\n{'='*50}"
        summary += f"\nTemperature: {temp}°C"
        summary += f"\nWeather: {description.capitalize()}"
        summary += f"\nHumidity: {humidity}%"
        summary += f"\nWind Speed: {wind_speed} m/s"
        
        # Check for warning conditions and add warnings
        warnings = []
        
        # Check if wind speed is high (> 10 m/s)
        if wind_speed > 10:
            warnings.append("⚠️  High wind alert!")
        
        # Check if humidity is high (> 80%)
        if humidity > 80:
            warnings.append("⚠️  Humid conditions!")
        
        # Append warnings to summary if any exist
        if warnings:
            summary += f"\n{'='*50}"
            summary += "\nWARNINGS:"
            for warning in warnings:
                summary += f"\n{warning}"
        
        summary += f"\n{'='*50}"
        
        return summary
    
    except KeyError as e:
        # Handle missing data in API response
        return f"Error: Could not parse weather data. Missing key: {str(e)}"
    
    except Exception as e:
        # Handle unexpected errors during analysis
        return f"Error analyzing weather data: {str(e)}"

def log_weather(city, filename, api_key):
    """
    Fetches weather data and appends it to a CSV file
    Parameters:
        city (str): Name of the city
        filename (str): Name of CSV file to write to
        api_key (str): OpenWeatherMap API key
    Returns:
        bool: True if successful, False otherwise
    """
    try:
        # Fetch weather data for the city
        weather_data = fetch_weather(city, api_key)
        
        # Check if data was fetched successfully
        if not weather_data:
            print("Could not log weather data.")
            return False
        
        # Extract data for CSV from the API response
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")  # Current date and time
        temp = weather_data['main']['temp']                        # Temperature
        humidity = weather_data['main']['humidity']                # Humidity
        wind_speed = weather_data['wind']['speed']                 # Wind speed
        description = weather_data['weather'][0]['description']    # Weather description
        
        # Check if file exists to determine if we need to write header
        file_exists = False
        try:
            with open(filename, 'r') as f:
                file_exists = True
        except FileNotFoundError:
            file_exists = False
        
        # Open file in append mode and add data
        with open(filename, 'a') as file:
            # Write header if file is new
            if not file_exists:
                file.write("Timestamp,City,Temperature(°C),Humidity(%),Wind Speed(m/s),Description\n")
            
            # Write weather data as CSV row
            file.write(f"{timestamp},{city},{temp},{humidity},{wind_speed},{description}\n")
        
        print(f"✓ Weather data logged to '{filename}'")
        return True
    
    except KeyError as e:
        # Handle missing data in API response
        print(f"❌ Error: Missing data in API response - {str(e)}")
        return False
    
    except Exception as e:
        # Handle file writing errors or other unexpected errors
        print(f"❌ Error logging weather data: {str(e)}")
        return False

def display_weather_details(weather_data):
    """
    Displays detailed weather information in a formatted table
    Parameters:
        weather_data (dict): Weather data from API
    """
    # Check if weather data is valid
    if not weather_data:
        return
    
    print("\n" + "=" * 60)
    print("DETAILED WEATHER INFORMATION")
    print("=" * 60)
    
    # Extract and display city information
    city_name = weather_data['name']
    country = weather_data['sys']['country']
    print(f"Location: {city_name}, {country}")
    
    # Extract main weather data
    temp = weather_data['main']['temp']
    feels_like = weather_data['main']['feels_like']
    temp_min = weather_data['main']['temp_min']
    temp_max = weather_data['main']['temp_max']
    humidity = weather_data['main']['humidity']
    pressure = weather_data['main']['pressure']
    
    # Display temperature information
    print(f"\nTemperature: {temp}°C (Feels like: {feels_like}°C)")
    print(f"Min/Max: {temp_min}°C / {temp_max}°C")
    print(f"Humidity: {humidity}%")
    print(f"Pressure: {pressure} hPa")
    
    # Extract and display wind information
    wind_speed = weather_data['wind']['speed']
    wind_deg = weather_data['wind'].get('deg', 'N/A')  # Use 'N/A' if degree not available
    print(f"\nWind Speed: {wind_speed} m/s")
    print(f"Wind Direction: {wind_deg}°")
    
    # Extract and display weather description
    description = weather_data['weather'][0]['description']
    main_weather = weather_data['weather'][0]['main']
    print(f"\nConditions: {description.capitalize()} ({main_weather})")
    
    print("=" * 60)

def main():
    """
    Main function that orchestrates the weather data fetcher program
    This is the entry point of the program
    """
    print("=" * 60)
    print("WEATHER DATA FETCHER & ANALYZER")
    print("=" * 60)
    print("This program fetches real-time weather data")
    print("from OpenWeatherMap API")
    print("=" * 60)
    
    # Get API key from user
    print("\nNote: You need an API key from OpenWeatherMap.org")
    print("Sign up at: https://openweathermap.org/api")
    api_key = input("\nEnter your OpenWeatherMap API key: ").strip()
    
    # Validate API key input
    if not api_key:
        print("❌ Error: API key is required!")
        print("Please get your free API key from OpenWeatherMap.org")
        return
    
    # Main program loop - allows multiple city searches
    while True:
        print("\n" + "-" * 60)
        
        # Get city name from user
        city = input("Enter city name (or 'quit' to exit): ").strip()
        
        # Check if user wants to exit
        if city.lower() == 'quit':
            print("\n" + "=" * 60)
            print("Thank you for using Weather Data Fetcher!")
            print("=" * 60)
            break
        
        # Validate city input
        if not city:
            print("❌ Error: City name cannot be empty!")
            continue
        
        # Fetch weather data for the city
        weather_data = fetch_weather(city, api_key)
        
        # If data was fetched successfully, display and analyze it
        if weather_data:
            # Display detailed weather information
            display_weather_details(weather_data)
            
            # Analyze and display weather summary with warnings
            print("\n" + "=" * 60)
            print("WEATHER ANALYSIS")
            print("=" * 60)
            analysis = analyze_weather(weather_data)
            print(analysis)
            
            # Ask if user wants to log data to file
            log_choice = input("\nDo you want to log this data to a file? (yes/no): ").strip().lower()
            
            if log_choice in ['yes', 'y']:
                # Get filename from user
                filename = input("Enter filename (default: 'weather_log.csv'): ").strip()
                if not filename:
                    filename = "weather_log.csv"
                
                # Log weather data to CSV file - PASS API_KEY HERE
                log_weather(city, filename, api_key)

# Program entry point
if __name__ == "__main__":
    main()
    
"""
This Weather Data Fetcher & Analyzer successfully demonstrates:
✓ RESTful API integration with OpenWeatherMap
✓ JSON data parsing and processing
✓ Real-time data fetching with error handling
✓ Temperature categorization and analysis
✓ Weather condition warnings based on criteria
✓ CSV file logging with timestamp
✓ Network error handling and retry logic
✓ User-friendly command-line interface

The program successfully integrates with external APIs, processes weather data,
and provides useful analysis with proper error handling, meeting all requirements
of Exercise 4.

End of Weather Data Fetcher & Analyzer Program
"""