# NWS Logger by rock826real

# Required dependencies to run the logger
import requests
import os
import time
from datetime import datetime
from geopy.geocoders import Nominatim

# NWS Headers
HEADERS = {
    'User-Agent': '(myweatherapp.com, contact@myweatherapp.com)',
    'Accept': 'application/geo+json',
}

# Prints choices you can select in terminal/console
choices = ["[ 1 ]: Active Alerts Logger (State)","[ 2 ]: Active Alerts Logger (Zone ID)",
           "[ 3 ]: Specific Alert Logger","[ 4 ]: Constant Alert Logger (Zone ID)", 
           "[ 5 ]: Constant Alert Logger (Location)"]

# Prints the choices in terminal/console
for i in choices:
  print(i)

# Loop that prompts the user to select a valid choice, or it prompts the user again (choices are stored in the array)
while True:
   choice = input("Enter a choice: ").strip()
   if choice in ["1", "2", "3", "4", "5"]:
      break
   print("Invalid choice, dumbass.")

# Function that executes when the user selects choice 1
def alerts():
   state = input("Enter state abbreviation (e.g. CA): ").strip().upper()
   time = datetime.now().strftime("%I-%M-%S-%p").strip().strip('"').strip("'")
   date = datetime.now().strftime("%m-%d-%Y")
   path = input("Enter the path where you want to store the logs: ")

   
   output_dir = os.path.join(path, "NWS Data", "active-alerts", f"active-alerts_{date}", f"active-alerts_{state}", time)
     
   os.makedirs(output_dir, exist_ok=True)
   print("Saving files to:", output_dir)
     
     
   response = requests.get(f'https://api.weather.gov/alerts?active=true&area={state}&limit=500').json()
     
     
   for i, x in enumerate(response['features'], start=1):
      print(x['properties']['headline'])
      print('\n')
      print(x['properties']['description'])
      print('\n********\n')
     
      with open(os.path.join(output_dir, f"alert_{i}.txt"), 'w', encoding='utf-8') as f:
         f.write(x['properties']['headline'] + '\n\n')
         f.write(x['properties']['description'])

# Function that executes when the user selects choice 2
def zoneidalerts():
   zone = input("Enter the zone ID (e.g. ILZ006): ").strip().upper()
   time = datetime.now().strftime("%I-%M-%S-%p").strip().strip('"').strip("'")
   date = datetime.now().strftime("%m-%d-%Y")
   path = input("Enter the path where you want to store the logs: ")

   
   output_dir = os.path.join(path, "NWS Data", "zone-id-alerts", f"zone-id-alerts_{date}", f"zone-id-alerts_{zone}", time)
     
   os.makedirs(output_dir, exist_ok=True)
   print("Saving files to:", output_dir)
     
     
   response = requests.get(f'https://api.weather.gov/alerts?active=true&zone={zone}&limit=500').json()
     
     
   for i, x in enumerate(response['features'], start=1):
      print(x['properties']['headline'])
      print('\n')
      print(x['properties']['description'])
      print('\n********\n')
     
      with open(os.path.join(output_dir, f"alert_{i}.txt"), 'w', encoding='utf-8') as f:
         f.write(x['properties']['headline'] + '\n\n')
         f.write(x['properties']['description'])

# Function that executes when the user selects choice 3
def specific():
   type = input("Enter the desired warning, watch, advisory, or outlook type (e.g. Tornado Warning): ").strip().title().replace(" ", "%20")
   typefilename = type.replace("%20", "-").lower()
   time = datetime.now().strftime("%I-%M-%S-%p").strip().strip('"').strip("'")
   date = datetime.now().strftime("%m-%d-%Y")
   path = input("Enter the path where you want to store the logs: ")

   choices = ["[ 1 ]: Log by State","[ 2 ]: Log by Zone ID","[ 3 ]: Log by Location","[ 4 ]: Log All"]

   for i in choices:
    print(i)

   while True:
    choice = input("Enter a choice: ").strip()
    if choice in ["1", "2","3", "4"]:
      break
    print("Invalid choice, dumbass.")

   if choice == "1":
     state = input("Enter the state abbreviation (e.g. CA): ").strip().upper()
     output_dir = os.path.join(path, "NWS Data", "specific-alerts", f"{typefilename}", f"{typefilename}_{date}", f"{typefilename}_{state}", time)
     os.makedirs(output_dir, exist_ok=True)
     print("Saving files to:", output_dir)
          
          
     response = requests.get(f'https://api.weather.gov/alerts?active=true&event={type}&area={state}&limit=500').json()
          
          
     for i, x in enumerate(response['features'], start=1):
       print(x['properties']['headline'])
       print('\n')
       print(x['properties']['description'])
       print('\n********\n')
          
       with open(os.path.join(output_dir, f"alert_{i}.txt"), 'w', encoding='utf-8') as f:
          f.write(x['properties']['headline'] + '\n\n')
          f.write(x['properties']['description'])

   elif choice == "2":
        zoneid = input("Enter the zone ID (e.g. ILZ006): ").strip().upper()
        output_dir = os.path.join(path, "NWS Data", "specific-alerts", f"{typefilename}", f"{typefilename}_{date}", f"{typefilename}_{zoneid}", time)
        os.makedirs(output_dir, exist_ok=True)
        print("Saving files to:", output_dir)
        
        response = requests.get(f'https://api.weather.gov/alerts?active=true&event={type}&zone={zoneid}&limit=500').json()
        
        for i, x in enumerate(response['features'], start=1):
          print(x['properties']['headline'])
          print('\n')
          print(x['properties']['description'])
          print('\n********\n')
        
          with open(os.path.join(output_dir, f"alert_{i}.txt"), 'w', encoding='utf-8') as f:
             f.write(x['properties']['headline'] + '\n\n')
             f.write(x['properties']['description'])
   
   elif choice == "3":
        geolocator = Nominatim(user_agent="my_geocoder_app")
        location_in = input("Enter your location (e.g. Chicago, IL): ").strip().upper()
        location = geolocator.geocode(location_in)

        output_dir = os.path.join(path, "NWS Data", "specific-alerts", f"{typefilename}", f"{typefilename}_{date}", f"{typefilename}_{location_in}", time)
        os.makedirs(output_dir, exist_ok=True)
        print("Saving files to:", output_dir)
                
        response = requests.get(f'https://api.weather.gov/alerts?active=true&event={type}&point={location.latitude}%2C{location.longitude}&limit=500').json()
                
        for i, x in enumerate(response['features'], start=1):
            print(x['properties']['headline'])
            print('\n')
            print(x['properties']['description'])
            print('\n********\n')
                
            with open(os.path.join(output_dir, f"alert_{i}.txt"), 'w', encoding='utf-8') as f:
                f.write(x['properties']['headline'] + '\n\n')
                f.write(x['properties']['description'])

   elif choice == "4":
     output_dir = os.path.join(path, "NWS Data", "specific-alerts", f"{typefilename}", f"{typefilename}_{date}", f"{typefilename}_all", time)
     os.makedirs(output_dir, exist_ok=True)
     print("Saving files to:", output_dir)
     
     response = requests.get(f'https://api.weather.gov/alerts?active=true&event={type}&limit=500').json()
     
     for i, x in enumerate(response['features'], start=1):
       print(x['properties']['headline'])
       print('\n')
       print(x['properties']['description'])
       print('\n********\n')
     
       with open(os.path.join(output_dir, f"alert_{i}.txt"), 'w', encoding='utf-8') as f:
          f.write(x['properties']['headline'] + '\n\n')
          f.write(x['properties']['description'])

# Function that executes when the user selects choice 4
def monitor_nws_warnings_zone():
    zone = input("Enter the zone ID (e.g. ILZ006): ").strip().upper()
    poll_interval_seconds = int(input("Enter the interval in seconds (e.g. 60): ").strip())

    headers = {
        'User-Agent': '(myweatherapp.com, contact@myweatherapp.com)',
        'Accept': 'application/geo+json',
    }
    
    url = f'https://api.weather.gov/alerts?active=true&zone={zone}&limit=500'
    
    print(f"Starting NWS warning monitor for {zone.upper()}. Interval: {poll_interval_seconds}s.")
    print("Press Ctrl+C to stop.")
    
    try:
        while True:
            try:
                response = requests.get(url, headers=headers, timeout=10)
                
                if response.status_code == 200:
                    data = response.json()
                    features = data.get('features', [])
                    
                    timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
                    print(f'\n[{timestamp}] Called API. Total active events: {len(features)}''\n')
                    
                    for alert in features:
                        props = alert.get('properties', {})
                        event = props.get('event', '')

                        if 'Warning' or 'Watch' or 'Advisory' or 'Outlook' in event:
                            headline = props.get('headline', 'No headline available')
                            area = props.get('areaDesc', 'Unknown area')
                            desc = props.get('description', 'Desc not found')
                            severity = props.get('severity', 'Unknown')
                            instruction = props.get('instruction', 'Instructions not found')
                            effective = props.get('effective', 'Unknown')
                            expires = props.get('expires', 'Unknown')

                            print(f'[{severity.upper()}] {event}''\n')
                            print(f'Headline: {headline}''\n')
                            print(f'Area(s) Affected: {area}''\n')
                            print('\n********\n')
                            print('Description: \n'f'{desc}''\n')
                            print('\n********\n')
                            print(f'Instruction(s): \n'f'{instruction}''\n')
                            print('\n********\n')
                            print(f'Issued: {effective}''\n')
                            print(f'Expires: {expires}''\n')

                else:
                    print(f'Error: API returned status code {response.status_code}')
                    
            except requests.exceptions.RequestException as e:
                print(f'Network error encountered: {e}')
      
            time.sleep(poll_interval_seconds)
            
    except KeyboardInterrupt:
        print('\nMonitor stopped cleanly by user. Exiting.')

# Function that executes when the user selects choice 5
def monitor_nws_warnings_location():
    geolocator = Nominatim(user_agent="my_geocoder_app")

    location_in = input("Enter your location (e.g. Chicago, IL): ").strip().upper()
    poll_interval_seconds = int(input("Enter the interval in seconds (e.g. 60): ").strip())

    location = geolocator.geocode(location_in)

    headers = {
        'User-Agent': '(myweatherapp.com, contact@myweatherapp.com)',
        'Accept': 'application/geo+json',
    }
    
    url = f'https://api.weather.gov/alerts?active=true&point={location.latitude}%2C{location.longitude}&limit=500'
    
    print(f"Starting NWS warning monitor for {location_in.upper()}. Interval: {poll_interval_seconds}s.")
    print("Press Ctrl+C to stop.")
    
    try:
        while True:
            try:
                response = requests.get(url, headers=headers, timeout=10)
                if response.status_code == 200:
                    data = response.json()
                    features = data.get('features', [])
                    
                    timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
                    print(f'\n[{timestamp}] Called API. Total active events: {len(features)}''\n')
                    
                    for alert in features:
                        props = alert.get('properties', {})
                        event = props.get('event', '')

                        if 'Warning' or 'Watch' or 'Advisory' or 'Outlook' in event:
                            headline = props.get('headline', 'No headline available')
                            area = props.get('areaDesc', 'Unknown area')
                            desc = props.get('description', 'Desc not found')
                            severity = props.get('severity', 'Unknown')
                            instruction = props.get('instruction', 'Instructions not found')
                            effective = props.get('effective', 'Unknown')
                            expires = props.get('expires', 'Unknown')

                            print(f'[{severity.upper()}] {event}''\n')
                            print(f'Headline: {headline}''\n')
                            print(f'Area(s) Affected: {area}''\n')
                            print('\n********\n')
                            print('Description: \n'f'{desc}''\n')
                            print('\n********\n')
                            print(f'Instruction(s): \n'f'{instruction}''\n')
                            print('\n********\n')
                            print(f'Issued: {effective}''\n')
                            print(f'Expires: {expires}''\n')

                else:
                    print(f'Error: API returned status code {response.status_code}')
                    
            except requests.exceptions.RequestException as e:
                print(f'Network error encountered: {e}')
      
            time.sleep(poll_interval_seconds)
            
    except KeyboardInterrupt:
        print('\nMonitor stopped cleanly by user. Exiting.')

# If statements that get executed per the user's choice
if choice == "1":
 print("\033[H\033[2J", end="")
 alerts()

elif choice == "2":
 print("\033[H\033[2J", end="")
 zoneidalerts()

elif choice == "3":
 print("\033[H\033[2J", end="")
 specific()

elif choice == "4":
 print("\033[H\033[2J", end="")
 monitor_nws_warnings_zone()

elif choice == "5":
 print("\033[H\033[2J", end="")
 monitor_nws_warnings_location()
