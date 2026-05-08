from flask import Flask, render_template, request, jsonify
import requests

app = Flask(__name__)

def get_weather(city_name):
    url = f"https://wttr.in/{city_name}?format=j1"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
    }

    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        data = response.json()

        current = data["current_condition"][0]
        weather_data = {
            "city": city_name,
            "temperature": current["temp_C"],
            "weather_desc": current["weatherDesc"][0]["value"],
            "wind_dir": current["winddir16Point"],
            "wind_speed": current["windspeedKmph"],
            "humidity": current["humidity"],
            "visibility": current["visibility"],
            "pressure": current["pressure"],
            "cloudcover": current["cloudcover"],
            "feels_like": current["FeelsLikeC"],
            "uv_index": current["uvIndex"],
            "sunrise": data["weather"][0]["astronomy"][0]["sunrise"],
            "sunset": data["weather"][0]["astronomy"][0]["sunset"]
        }

        forecast = []
        for day in data["weather"][:3]:
            forecast.append({
                "date": day["date"],
                "max_temp": day["maxtempC"],
                "min_temp": day["mintempC"],
                "desc": day["hourly"][4]["weatherDesc"][0]["value"],
                "icon": day["hourly"][4]["weatherIconUrl"][0]["value"]
            })
        
        weather_data["forecast"] = forecast
        return {"success": True, "data": weather_data}

    except requests.exceptions.HTTPError as e:
        return {"success": False, "message": f"服务器错误：{e}"}
    except requests.exceptions.ConnectionError:
        return {"success": False, "message": "连接失败，请检查你的网络是否正常！"}
    except requests.exceptions.Timeout:
        return {"success": False, "message": "请求超时，服务器响应太慢了"}
    except Exception as e:
        return {"success": False, "message": f"未知错误：{e}"}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/weather', methods=['GET'])
def api_weather():
    city = request.args.get('city', '')
    if not city.strip():
        return jsonify({"success": False, "message": "城市名不能为空"})
    
    result = get_weather(city)
    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)