from flask import Flask, render_template, jsonify
import pandas as pd

app = Flask(__name__)

stations = pd.read_csv("data/stations.txt", skiprows=17)
stations = stations[["STAID","STANAME                                 " ]]
@app.route("/")
def home():

    return render_template("home.html", data=stations.to_html())


@app.route("/api/v1/<station>/<date>")
def about(station, date):
    try:
        station_file = f"TG_STAID{station.zfill(6)}.txt"
        filename = f"data/{station_file}"
        df = pd.read_csv(filename, skiprows=20, parse_dates=["    DATE"])
        
        temperature = df.loc[df['    DATE' ]==date]['   TG'].squeeze() / 10
        return jsonify({
            "station": station,
            "date": date,
            "temperature": temperature,
        })
    except TypeError as e:
        return jsonify({
            "error": "Type error",
            "details": str(e),
        }), 500

## Data for one station
@app.route("/api/v1/<station>")
def all_data(station: str):
    station_file = f"TG_STAID{station.zfill(6)}.txt"
    filename = f"data/{station_file}"
    df = pd.read_csv(filename, skiprows=20, parse_dates=["    DATE"])
    result = df.to_dict(orient="records")
    return result

@app.route("/api/v1/yearly/<station>/<year>")
def year(station, year):
    station_file = f"TG_STAID{station.zfill(6)}.txt"
    filename = f"data/{station_file}"
    df = pd.read_csv(filename, skiprows=20)
    df["    DATE"]=df["    DATE"].astype(str)
    result = df[df["    DATE"].str.startswith(str(year))].to_dict(orient="records") # type: ignore
    return jsonify(result) 


if __name__ == "__main__":
    app.run(debug=True)
