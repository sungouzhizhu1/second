import requests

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
        weather_desc = current["weatherDesc"][0]["value"]
        temp_C = current["temp_C"]
        humidity = current["humidity"]
        wind_dir = current["winddir16Point"]
        wind_km = current["windspeedKmph"]
        visibility = current["visibility"]
        pressure = current["pressure"]
        cloudcover = current["cloudcover"]

        print("=" * 50)
        print(f"📍 城市：{city_name}")
        print(f"🌡 温度：{temp_C}℃")
        print(f"🌤 天气状况：{weather_desc}")
        print(f"💨 风向：{wind_dir}")
        print(f"💨 风速：{wind_km} km/h")
        print(f"💧 湿度：{humidity}%")
        print(f"👁 能见度：{visibility} km")
        print(f"� 气压：{pressure} mb")
        print(f"☁️  云量：{cloudcover}%")
        print("=" * 50)

        print("\n未来3天天气预报：")
        for i, day in enumerate(data["weather"][:3]):
            date = day["date"]
            max_temp = day["maxtempC"]
            min_temp = day["mintempC"]
            desc = day["hourly"][4]["weatherDesc"][0]["value"]
            print(f"  {date}: {desc}, 最高{max_temp}℃ / 最低{min_temp}℃")

    except requests.exceptions.HTTPError as e:
        print(f"❌ 服务器错误：{e}")
    except requests.exceptions.ConnectionError:
        print("❌ 连接失败，请检查你的网络是否正常！")
    except requests.exceptions.Timeout:
        print("❌ 请求超时，服务器响应太慢了")
    except Exception as e:
        print(f"❌ 未知错误：{e}")

def main():
    print("===== Python 实时天气查询小程序 =====")
    print("支持城市：全国所有城市（如 绍兴、杭州、北京）")
    while True:
        city = input("\n请输入要查询的城市名（输入 q 退出）：")
        if city.lower() == "q":
            print("👋 程序已退出，下次再见！")
            break
        if not city.strip():
            print("⚠️  城市名不能为空，请重新输入！")
            continue
        get_weather(city)

if __name__ == "__main__":
    main()