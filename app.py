import streamlit as st
import pandas as pd
import folium
from streamlit_folium import st_folium
from streamlit_option_menu import option_menu
from folium.features import CustomIcon
import plotly.express as px

st.set_page_config(
    page_title="CrowdFlow",
    layout="wide"
)

with st.sidebar:

    selected = option_menu(
        "🚌 CrowdFlow",
        [
            "Dashboard",
            "Seat Layout",
            "Recommendation",
            "GPS Tracking"
        ],
        icons=[
            "house",
            "grid",
            "check-circle",
            "geo-alt"
        ],
        default_index=0
    )
    
if selected == "Dashboard":
    
    routes = {

    ("Coimbatore","Thanjavur"): [

        {
            "Bus":"TN38 AB 1234",
            "Route":"Coimbatore → Karur → Trichy → Thanjavur",
            "Occupancy":90
        },

        {
            "Bus":"TN37 CD 5678",
            "Route":"Coimbatore → Namakkal → Trichy → Thanjavur",
            "Occupancy":50
        },

        {
            "Bus":"TN39 EF 9012",
            "Route":"Coimbatore → Erode → Trichy → Thanjavur",
            "Occupancy":60
        }

    ],

    ("Coimbatore","Chennai"): [

        {
            "Bus":"TN22 AA 1111",
            "Route":"Coimbatore → Salem → Vellore → Chennai",
            "Occupancy":85
        },

        {
            "Bus":"TN22 BB 2222",
            "Route":"Coimbatore → Erode → Krishnagiri → Chennai",
            "Occupancy":45
        },

        {
            "Bus":"TN22 CC 3333",
            "Route":"Coimbatore → Salem → Chennai",
            "Occupancy":65
        }

    ],
    
    ("Chennai","Madurai"): [
        {"Bus":"TN01 AA 7777","Route":"Chennai → Villupuram → Madurai","Occupancy":90},
        {"Bus":"TN01 BB 8888","Route":"Chennai → Trichy → Madurai","Occupancy":50},
        {"Bus":"TN01 CC 9999","Route":"Chennai → Dindigul → Madurai","Occupancy":65}
    ],

     ("Chennai","Trichy"): [
        {"Bus":"TN01 DD 1010","Route":"Chennai → Villupuram → Trichy","Occupancy":75},
        {"Bus":"TN01 EE 2020","Route":"Chennai → Perambalur → Trichy","Occupancy":35},
        {"Bus":"TN01 FF 3030","Route":"Chennai → Ariyalur → Trichy","Occupancy":55}
    ],
     
     ("Chennai","Salem"): [
        {"Bus":"TN01 GG 4040","Route":"Chennai → Vellore → Salem","Occupancy":95},
        {"Bus":"TN01 HH 5050","Route":"Chennai → Krishnagiri → Salem","Occupancy":45},
        {"Bus":"TN01 II 6060","Route":"Chennai → Dharmapuri → Salem","Occupancy":70}
    ],
     
     ("Madurai","Coimbatore"): [
        {"Bus":"TN58 JJ 7070","Route":"Madurai → Dindigul → Coimbatore","Occupancy":88},
        {"Bus":"TN58 KK 8080","Route":"Madurai → Palani → Coimbatore","Occupancy":42},
        {"Bus":"TN58 LL 9090","Route":"Madurai → Oddanchatram → Coimbatore","Occupancy":60}
    ],
     
     ("Madurai","Chennai"): [
        {"Bus":"TN58 MM 1112","Route":"Madurai → Trichy → Chennai","Occupancy":82},
        {"Bus":"TN58 NN 1314","Route":"Madurai → Villupuram → Chennai","Occupancy":48},
        {"Bus":"TN58 OO 1516","Route":"Madurai → Chengalpattu → Chennai","Occupancy":65}
    ],
     
    ("Madurai","Trichy"): [
        {"Bus":"TN58 PP 1718","Route":"Madurai → Trichy","Occupancy":70},
        {"Bus":"TN58 QQ 1920","Route":"Madurai → Melur → Trichy","Occupancy":30},
        {"Bus":"TN58 RR 2122","Route":"Madurai → Manapparai → Trichy","Occupancy":55}
    ],
    
    ("Trichy","Chennai"): [
        {"Bus":"TN45 VV 2930","Route":"Trichy → Villupuram → Chennai","Occupancy":80},
        {"Bus":"TN45 WW 3132","Route":"Trichy → Tindivanam → Chennai","Occupancy":45},
        {"Bus":"TN45 XX 3334","Route":"Trichy → Chengalpattu → Chennai","Occupancy":60}
    ],
    
    ("Thanjavur","Coimbatore"): [
        {"Bus":"TN49 YY 3536","Route":"Thanjavur → Trichy → Coimbatore","Occupancy":85},
        {"Bus":"TN49 ZZ 3738","Route":"Thanjavur → Karur → Coimbatore","Occupancy":40},
        {"Bus":"TN49 AB 3940","Route":"Thanjavur → Erode → Coimbatore","Occupancy":58}
    ],
    
    
    ("Coimbatore","Madurai"): [

        {
            "Bus":"TN58 DD 4444",
            "Route":"Coimbatore → Dindigul → Madurai",
            "Occupancy":95
        },

        {
            "Bus":"TN58 EE 5555",
            "Route":"Coimbatore → Palani → Madurai",
            "Occupancy":40
        },

        {
            "Bus":"TN58 FF 6666",
            "Route":"Coimbatore → Oddanchatram → Madurai",
            "Occupancy":70
        }

    ]
    
 }
    source = st.selectbox(
    "📍 From",
    [
        "Coimbatore",
        "Chennai",
        "Madurai"
    ]
)

    destination = st.selectbox(
    "📍 To",
    [
        "Thanjavur",
        "Trichy",
        "Salem",
        "Chennai",
        "Madurai"
    ]
)
    
    
    selected_buses = routes.get(
    (source,destination),
    []
)
    
    recommended = min(
    selected_buses,
    key=lambda x: x["Occupancy"]
)
    
    st.success(f"""
⭐ Recommended Bus

🚌 {recommended['Bus']}

📍 {recommended['Route']}

👥 Occupancy : {recommended['Occupancy']}%
""")
    
    for bus in selected_buses:

        if bus["Occupancy"] >= 80:

            st.error(f"""
            🚌 {bus['Bus']}

            📍 {bus['Route']}

            👥 Occupancy : {bus['Occupancy']}%
            """)

        elif bus["Occupancy"] <= 55:

            st.success(f"""
            🚌 {bus['Bus']}

            📍 {bus['Route']}

            👥 Occupancy : {bus['Occupancy']}%
            """)

        else:

            st.warning(f"""
            🚌 {bus['Bus']}

            📍 {bus['Route']}

            👥 Occupancy : {bus['Occupancy']}%
            """)
 
    buses = [
    {"Bus":"SMT","Seats":40,"Occupied":40},
    {"Bus":"JAYAKADA","Seats":40,"Occupied":20},
    {"Bus":"PRP","Seats":40,"Occupied":25}
]
    
    df = pd.DataFrame(buses)

    df["Occupancy %"] = (df["Occupied"]/df["Seats"])*100

    recommended_bus = df.loc[df["Occupancy %"].idxmin()]

    st.title("🚌 CrowdFlow Dashboard")

    st.success(
        f"""
        ✅ Recommended Bus: {recommended_bus['Bus']}

        Occupancy: {recommended_bus['Occupancy %']:.0f}%

        Available Seats:
        {recommended_bus['Seats']-recommended_bus['Occupied']}
        """
    )

    st.dataframe(df, use_container_width=True)
    
elif selected == "Seat Layout":

    st.title("🚌 Bus Seat Selection")

    selected_bus = st.selectbox(
        "Select Bus",
        ["SMT", "JAYAKADA", "PRP"]
    )

    if selected_bus == "SMT":
        occupied = list(range(1, 41))

    elif selected_bus == "JAYAKADA":
        occupied = [2,4,5,8,10,12,15,18,20,22,25,28]

    else:
        occupied = [1,3,6,7,9,11,14,17,19,21,24,27]

    st.markdown(
        """
        <h3 style='text-align:center'>
        🚍 DRIVER
        </h3>
        """,
        unsafe_allow_html=True
    )

    seat = 1

    for row in range(10):

        c1, c2, gap, c3, c4 = st.columns(
            [1,1,0.6,1,1]
        )

        seats = [c1, c2, c3, c4]

        for col in seats:

            if seat <= 40:

                if seat in occupied:

                    color = "#ff4d4d"
                    status = "Occupied"

                else:

                    color = "#00c853"
                    status = "Available"

                col.markdown(
                    f"""
                    <div style="
                    background:{color};
                    color:white;
                    text-align:center;
                    border-radius:10px;
                    padding:18px;
                    margin:6px;
                    font-size:18px;
                    font-weight:bold;
                    box-shadow:0px 2px 8px rgba(0,0,0,0.3);
                    ">
                    💺<br>
                    {seat}
                    </div>
                    """,
                    unsafe_allow_html=True
                )

                seat += 1

    st.markdown("<br>", unsafe_allow_html=True)

    col1,col2 = st.columns(2)

    with col1:
        st.error("🟥 Occupied Seat")

    with col2:
        st.success("🟩 Available Seat")
        
elif selected == "Recommendation":

    st.title("🤖 Smart Recommendation")

    st.error("🚫 SMT Full")

    st.success("""
        ✅ Suggested Alternative: JAYAKADA

        🪑 Available Seats: 20

        📊 Occupancy: 50%
    """)           
    
    st.subheader("🍩 Route Demand Analysis")

    demand_df = pd.DataFrame({
        "Route":[
            "Coimbatore → Chennai",
            "Coimbatore → Thanjavur",
            "Coimbatore → Madurai"
        ],
        "Passengers":[
            380,
            290,
            210
        ]
    })

    fig = px.pie(
        demand_df,
        names="Route",
        values="Passengers",
        hole=0.55,
        title="Route Demand Analysis"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.subheader("🤖 AI Recommendation Score")

    score = pd.DataFrame({
        "Bus":[
            "SMT",
            "JAYAKADA",
            "PRP"
        ],
        "Score":[
            10,
            95,
            70
        ]
    })

    st.bar_chart(
        score.set_index("Bus")
    )
    
    trend = pd.DataFrame({

        "Time":[
            "8 AM",
            "10 AM",
            "12 PM",
            "2 PM",
            "4 PM",
            "6 PM"
        ],

        "Passengers":[
            120,
            180,
            240,
            220,
            300,
            350
        ]
    })

    st.line_chart(
        trend.set_index("Time")
    )
    
elif selected == "GPS Tracking":

          
    st.title("📍 GPS Tracking")

    m = folium.Map(
    location=[11.0168,76.9558],
    zoom_start=15,
    tiles="OpenStreetMap"
)

    folium.Marker(
        [11.0168,76.9558],
        popup="SMT Full"
    ).add_to(m)

    folium.Marker(
        [11.0200,76.9600],
        popup="JAYAKADA Recommended"
    ).add_to(m)

    folium.Marker(
        [11.0130,76.9500],
        popup="PRP Moderate"
    ).add_to(m)

    st_folium(
        m,
        width=1200,
        height=600
    )
    
    bus_icon = CustomIcon(
    icon_image="https://cdn-icons-png.flaticon.com/512/3448/3448339.png",
    icon_size=(50,50)
)

    folium.Marker(
    [11.0200,76.9600],
    popup="🚌 Bus 2",
    icon=bus_icon
    ).add_to(m)

    folium.PolyLine(
    [
        [11.0168,76.9558],
        [11.0185,76.9575],
        [11.0200,76.9600]
    ],
    color="cyan",
    weight=6,
    opacity=0.8
).add_to(m)

    import time

    route = [
        [11.0168,76.9558],
        [11.0175,76.9565],
        [11.0185,76.9575],
        [11.0190,76.9585],
        [11.0200,76.9600]
    ]

    placeholder = st.empty()

    for point in route:

        m = folium.Map(
        location=point,
        zoom_start=15
        )

    folium.Marker(
        point,
        popup="🚌 Moving Bus"
    ).add_to(m)

    with placeholder:
        st_folium(
            m,
            width=1200,
            height=600
        )

    time.sleep(1)

    
    