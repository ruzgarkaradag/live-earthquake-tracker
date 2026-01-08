import pandas as pd
import folium
from folium import Element
from datetime import datetime


url = "https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/all_day.csv"
df = pd.read_csv(url)


df['readable_time'] = pd.to_datetime(df['time'])


print("-" * 50)
print("SYSTEM CHECK: LAST 5 EARTHQUAKES")
print(df[['readable_time', 'place', 'mag']].head(5))
print("-" * 50)


m = folium.Map(location=[39.0, 35.0], zoom_start=2) 

for index, row in df.iterrows():
    
    
    if row["mag"] > 4.5:
        color_code = 'red'
        radius_size = 8
        opacity_level = 0.8
        description = "HIGH MAGNITUDE"
    elif row["mag"] > 2.5:
        color_code = 'orange'
        radius_size = 5
        opacity_level = 0.7
        description = "Medium Magnitude"
    else:
        color_code = 'green'
        radius_size = 3
        opacity_level = 0.5
        description = "Low Magnitude"
        
    
    folium.CircleMarker(
        location=[row['latitude'], row['longitude']],
        radius=radius_size,
        color=color_code, 
        fill=True,
        fill_color=color_code, 
        fill_opacity=opacity_level,
        
        popup=f"<b>{description}</b><br>"
              f"Time: {row['readable_time']}<br>"
              f"Location: {row['place']}<br>"
              f"Magnitude: {row['mag']}"
    ).add_to(m)


signature_html = '''
 <div style="position: fixed; 
     bottom: 30px; left: 30px; width: 300px; height: 110px; 
     z-index:9999; font-size:14px;
     background-color: white; opacity: 0.9; padding: 10px; border-radius: 10px; border: 2px solid gray;">
     <b>Real-time Earthquake Tracker</b><br>
     <b>Data Source:</b> USGS (Global)<br>
     <b>Developer:</b> Ruzgar Karadag<br>
     <i>Legend: Green < 2.5 | Orange > 2.5 | Red > 4.5</i>
 </div>
 '''
m.get_root().html.add_child(Element(signature_html))


output_file = "live_earthquake_map.html"
m.save(output_file)

print(f"Map saved as '{output_file}'.")