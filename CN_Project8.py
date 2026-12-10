
from geographiclib.geodesic import Geodesic # Calculates geodesic distance
import tkinter as tk # Creates GUI
from tkinter import messagebox # Displays error message
import xml.etree.ElementTree as ET # Reads and processes the KML file (for XML based formats)
import math 
from pathlib import Path # Helps locate the KML file

# Get the KML file path ("__file__" indicates the same folder as this Python script)
KML_FILE = Path(__file__).with_name("Kabul_Pharmacies.kml")

# ================================================================
## Read pharmacy locations from the KML file
def read_pharmacies():

    # Read the KML file
    tree = ET.parse(KML_FILE)

    # Get the root element of the KML document
    root = tree.getroot()

    # Create an empty list to store pharmacy information
    pharmacies = []

    # Go through every element in the KML file
    for placemark in root.iter():

        # Check if the element is a Placemark
        if placemark.tag.endswith("Placemark"):

            # Get the pharmacy name
            name = "Unnamed pharmacy"

            for element in placemark:
                if element.tag.endswith("name") and element.text:
                    name = element.text.strip()
                    break

            # Find the Point element containing coordinates
            for element in placemark.iter():

                if element.tag.endswith("Point"):

                    # Find the coordinates inside Point
                    for coordinate_element in element.iter():

                        if coordinate_element.tag.endswith("coordinates"):

                            # KML coordinates are ordered: longitude, latitude, altitude
                            coordinates = coordinate_element.text.strip().split(",")

                            longitude = float(coordinates[0])
                            latitude = float(coordinates[1])

                            # Store the pharmacy information
                            pharmacies.append({
                                "name": name,
                                "latitude": latitude,
                                "longitude": longitude
                            })

                            break

                    break

    return pharmacies
# ================================================================

# ================================================================
## Calculate geodesic distance
def calculate_distance(lat1, lon1, lat2, lon2):

    # Calculate the geodesic distance using the WGS84 ellipsoid 
    result = Geodesic.WGS84.Inverse(lat1, lon1, lat2, lon2)
    
    # The "result" variable contains several info such as distance, initial azimuth and etc.
    # Extract the distance in meters ("s12" is the key for distance info in meters)
    distance = result["s12"]

    return distance
# ================================================================

# ================================================================
# Find the closest pharmacy
def find_nearest_pharmacy():

    try:
        # Get the coordinates entered by the user
        user_latitude = float(latitude_entry.get())
        user_longitude = float(longitude_entry.get())

        # Check whether the coordinates are valid
        if not -90 <= user_latitude <= 90:
            raise ValueError("Latitude must be between -90 and 90.")

        if not -180 <= user_longitude <= 180:
            raise ValueError("Longitude must be between -180 and 180.")

        # Read pharmacy locations from the KML file
        pharmacies = read_pharmacies()

        # Check if the KML file contains pharmacies
        if not pharmacies:
            messagebox.showerror("Error", "No pharmacy points found in the KML file.")
            return

        # Create an empty list for distances
        results = []

        # Calculate the distance to every pharmacy
        for pharmacy in pharmacies:

            distance = calculate_distance(
                user_latitude,
                user_longitude,
                pharmacy["latitude"],
                pharmacy["longitude"]
            )

            # Store the pharmacy and its distance
            results.append((distance, pharmacy))

        # Find the pharmacy with the smallest distance
        nearest_distance, nearest_pharmacy = min(results, key=lambda x: x[0])

        # Display the result
        result_label.config(
            text=(
                f"Closest Pharmacy: {nearest_pharmacy['name']}\n"
                f"Latitude: {nearest_pharmacy['latitude']}\n"
                f"Longitude: {nearest_pharmacy['longitude']}\n"
                f"Distance: {nearest_distance:.2f} meters"
            )
        )
        
    except ET.ParseError:
        messagebox.showerror("File Error", "The KML file is not valid.")
# ================================================================

# ================================================================
## Create the main application window
window = tk.Tk()

# Set the window title
window.title("Nearest Pharmacy Finder")

# Set the window dimensions
window.geometry("400x300")

# Create the latitude label
latitude_label = tk.Label(window, text="Enter Latitude (WGS84):")
latitude_label.pack(pady=5)

# Create the latitude input field
latitude_entry = tk.Entry(window)
latitude_entry.pack(pady=5)

# Create the longitude label
longitude_label = tk.Label(window, text="Enter Longitude (WGS84):")
longitude_label.pack(pady=5)

# Create the longitude input field
longitude_entry = tk.Entry(window)
longitude_entry.pack(pady=5)

# Create the search button
search_button = tk.Button(
    window,
    text="Find Nearest Pharmacy",
    command=find_nearest_pharmacy
)
search_button.pack(pady=15)

# Create a label to display the result
result_label = tk.Label(window, text="", justify="left")
result_label.pack(pady=10)
# ================================================================

## Start the application
window.mainloop()

