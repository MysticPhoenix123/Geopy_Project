import streamlit as st # used to create web apps using python. It imports the Streamlit library and gives it the short name "st" to build web apps.
from geopy.geocoders import Nominatim # Use to to identify data which is used in maps and navigation.

# Title
st.title("Geo - Coding And Reverse Geo - Coding App")
st.header("By Ilina")

# Option to choose mode
mode = st.radio("Select Mode:", ["Reverse Geocoding (Lat + Lon -> Address)","Forward Geocoding (Address -> Lat+Lon)"])

# Nominatim requires name
Locater = Nominatim(user_agent = "Geolocator") #Responsible for giving you the lat, long, and address (Related to Geocoding)


if mode == "Reverse Geocoding (Lat + Lon -> Address)":
# Ask for Lat and Lon numbers
    Lat = st.text_input("Enter Latitude: ")
    Lon = st.text_input("Enter Longitude: ")

    if st.button("Get Address"):
        if Lat and Lon:
            try:
                Lat = float(Lat)
                Lon = float(Lon)
                RGeo = Locater.reverse((Lat,Lon))
                
                if RGeo:
                    st.success(f"Address: {RGeo.address}")
                else:
                    st.warning("No Address is found based on these Coordinates")
            except:
                # Lat > 90 and Lat < -90 and Lon > 180 and Lon < -180
                st.error("Please enter valid numbers for latitude and longitude")
        else:
            st.warning("Enter numerical data for latitude and longitude")
else:
    address = st.text_input("Enter Address:","")


    if st.button("Get Coodinates"):
        if address:
                Geo = Locater.geocode(address)

                if Geo:
                    st.success(f"Latitude: {Geo.latitude},\n Longitude: {Geo.longitude}")
                else:
                    st.error("Please enter a valid address")
        else:
            st.warning("Please enter your prefered address")