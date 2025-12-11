import os
from dotenv import load_dotenv
import tinytuya

def main():
    load_dotenv()
    
    # Initialize Tuya Cloud connection
    cloud = tinytuya.Cloud(
        apiRegion=os.getenv("TUYA_REGION"),
        apiKey=os.getenv("TUYA_ACCESS_ID"),
        apiSecret=os.getenv("TUYA_ACCESS_SECRET")
    )
    
    device_id = os.getenv("TUYA_DEVICE_ID")
    
    # Query device status
    print(f"🌡️  Querying device {device_id}...")
    response = cloud.getstatus(device_id)
    
    if response.get('success'):
        print(f"\n✅ === {device_id} STATUS ===\n")
        
        result = response.get('result', [])
        for item in result:
            code = item.get('code')
            value = item.get('value')
            
            if code == 'va_temperature':
                print(f"🌡️  Temperature: {value/10:.1f}°C")
            elif code == 'va_humidity':
                print(f"💧 Humidity: {value}%")
            elif code == 'battery_percentage':
                print(f"🔋 Battery: {value}%")
            elif code == 'temp_alarm':
                print(f"⚠️  Temperature alarm: {value}")
            elif code == 'hum_alarm':
                print(f"⚠️  Humidity alarm: {value}")
    else:
        print(f"\n❌ Error: {response.get('msg')}")

if __name__ == "__main__":
    main()
