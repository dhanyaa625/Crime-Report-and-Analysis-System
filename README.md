# Crime Report and Analysis System (Bengaluru)

A Flask-based web application designed to report and analyze crime incidents in Bengaluru. The application allows users to submit crime details, geocodes the location dynamically using Nominatim OpenStreetMap API, and provides a set of analytical charts and maps using Folium, Chart.js, and Leaflet.

## Features

- 🚨 **Crime Reporting**: Report incidents with details like category, location name, and date.
- 🗺️ **Geocoding**: Automatically translates location names in Bengaluru to latitude and longitude coordinates.
- 📊 **Analytics Dashboard**: 
  - Monthly crime trends.
  - Day-of-week crime frequency analysis.
  - Location-based hot-spot statistics.
- 📍 **Interactive Map**: Visualize the reported crime hot-spots directly on an interactive map.
- 💾 **Data Storage**: Local CSV-based storage (`crimes.csv`) for easy portability and data management.

## Tech Stack

- **Backend**: Python (Flask)
- **Frontend**: HTML5, Vanilla CSS, JS (Chart.js, Leaflet)
- **Geocoding Service**: Nominatim OpenStreetMap API
- **Data Store**: CSV File (`crimes.csv`)

## Installation and Execution

### Prerequisites
- Python 3.8 or above installed on your system.

### Steps to Run Locally

1. **Clone the repository**:
   ```bash
   git clone https://github.com/dhanyaa625/Crime-Report-and-Analysis-System.git
   cd Crime-Report-and-Analysis-System
   ```

2. **Set up virtual environment (Optional but Recommended)**:
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install Dependencies**:
   ```bash
   pip install flask requests
   ```

4. **Run the Application**:
   ```bash
   python app.py
   ```

5. **Access the Web App**:
   Open your browser and navigate to `http://127.0.0.1:5000/`.

## Project Structure

```
├── app.py              # Main Flask application logic & routing
├── crimes.csv          # Local database storage for crime records
├── templates/          # HTML templates
│   ├── home.html       # Landing page
│   ├── index.html      # Main dashboard & report form
│   └── map.html        # Map rendering template
└── .gitignore          # Git exclusion file
```
