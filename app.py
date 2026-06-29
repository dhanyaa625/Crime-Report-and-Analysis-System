from flask import Flask, request, jsonify, render_template
import csv
import os
import requests
from collections import Counter
from datetime import datetime

app = Flask(__name__)

CSV_FILE = 'crimes.csv'

def get_location_coordinates(location_name):
    url = f"https://nominatim.openstreetmap.org/search?q={location_name},Bengaluru&format=json"
    headers = {'User-Agent': 'crime-analysis-system'}
    response = requests.get(url, headers=headers)
    data = response.json()
    if data:
        lat = float(data[0]['lat'])
        lon = float(data[0]['lon'])
        return lat, lon
    else:
        return None, None

def ensure_csv_headers():
    if not os.path.exists(CSV_FILE):
        with open(CSV_FILE, 'w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(['category', 'location', 'date', 'lat', 'lon'])

@app.route('/')
def home():
    return render_template("home.html")

@app.route('/report')
def report():
    return render_template("index.html")

@app.route('/report-crime', methods=['POST'])
def report_crime():
    data = request.get_json()
    category = data['category']
    location = data['location']
    date = data['date']

    lat, lon = get_location_coordinates(location)
    if lat is None or lon is None:
        return jsonify({"error": "Unknown location"}), 400

    ensure_csv_headers()
    
    existing_entries = set()
    if os.path.exists(CSV_FILE):
        with open(CSV_FILE, 'r') as file:
            reader = csv.reader(file)
            next(reader) 
            existing_entries = {tuple(row) for row in reader}

    new_entry = (category, location, date, str(lat), str(lon))
    
    if new_entry not in existing_entries:
        with open(CSV_FILE, 'a', newline='') as file:
            writer = csv.writer(file)
            if os.stat(CSV_FILE).st_size > 24:
                file.write('\n')
            writer.writerow([category, location, date, lat, lon])
        return jsonify({"message": "Crime reported successfully"})
    else:
        return jsonify({"message": "Duplicate entry - not saved"}), 200

@app.route('/get-crime-data')
def get_crime_data():
    start_date = request.args.get('start')
    end_date = request.args.get('end')
    
    crimes = []
    if os.path.exists(CSV_FILE):
        with open(CSV_FILE, 'r') as file:
            reader = csv.reader(file)
            next(reader) 
            for row in reader:
                if len(row) == 5:
                    try:
                        crime_date = row[2]
                        if start_date and crime_date < start_date:
                            continue
                        if end_date and crime_date > end_date:
                            continue
                            
                        crimes.append({
                            'category': row[0],
                            'location': row[1],
                            'date': crime_date,
                            'lat': float(row[3]),
                            'lon': float(row[4])
                        })
                    except (ValueError, IndexError):
                        continue
    return jsonify(crimes)

@app.route('/get-crime-stats')
def get_crime_stats():
    start_date = request.args.get('start')
    end_date = request.args.get('end')
    
    crime_counts = Counter()
    if os.path.exists(CSV_FILE):
        with open(CSV_FILE, 'r') as file:
            reader = csv.reader(file)
            next(reader) 
            for row in reader:
                if len(row) == 5:
                    try:
                        crime_date = row[2]
                        if start_date and crime_date < start_date:
                            continue
                        if end_date and crime_date > end_date:
                            continue
                        location = row[1]
                        crime_counts[location] += 1
                    except IndexError:
                        continue
    return jsonify(crime_counts)

@app.route('/get-crime-trends')
def get_crime_trends():
    start_date = request.args.get('start')
    end_date = request.args.get('end')
    
    monthly_counts = {}
    if os.path.exists(CSV_FILE):
        with open(CSV_FILE, 'r') as file:
            reader = csv.reader(file)
            next(reader) 
            for row in reader:
                if len(row) == 5:
                    try:
                        date = row[2]
                        if start_date and date < start_date:
                            continue
                        if end_date and date > end_date:
                            continue
                        month = date[:7]
                        monthly_counts[month] = monthly_counts.get(month, 0) + 1
                    except IndexError:
                        continue
    
    sorted_months = sorted(monthly_counts.items())
    return jsonify({
        'months': [item[0] for item in sorted_months],
        'counts': [item[1] for item in sorted_months]
    })

@app.route('/get-day-stats')
def get_day_stats():
    start_date = request.args.get('start')
    end_date = request.args.get('end')
    
    day_counts = {
        'Monday': 0,
        'Tuesday': 0,
        'Wednesday': 0,
        'Thursday': 0,
        'Friday': 0,
        'Saturday': 0,
        'Sunday': 0
    }
    
    if os.path.exists(CSV_FILE):
        with open(CSV_FILE, 'r') as file:
            reader = csv.reader(file)
            next(reader) 
            for row in reader:
                if len(row) == 5:
                    try:
                        date_str = row[2]
                        if start_date and date_str < start_date:
                            continue
                        if end_date and date_str > end_date:
                            continue
                        date_obj = datetime.strptime(date_str, '%Y-%m-%d')
                        day_name = date_obj.strftime('%A')
                        day_counts[day_name] += 1
                    except (ValueError, IndexError):
                        continue
    
    return jsonify(day_counts)

if __name__ == '__main__':
    ensure_csv_headers()
    app.run(debug=True)