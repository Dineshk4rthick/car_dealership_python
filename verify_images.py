"""
Verify car images in database
"""
from database import Database

db = Database()
cars = db.get_all_cars()

print("=" * 80)
print("CARS WITH IMAGES")
print("=" * 80)

local_count = 0
url_count = 0

for car in cars[:10]:
    brand = car[1]
    model = car[2]
    image_url = car[8] if len(car) > 8 else "No image"
    
    if image_url and '/static/images/cars/' in image_url:
        local_count += 1
        print(f"📁 {brand} {model}: {image_url}")
    elif image_url and image_url.startswith('http'):
        url_count += 1
        print(f"🌐 {brand} {model}: {image_url[:50]}...")
    else:
        print(f"❌ {brand} {model}: No image")

print(f"\n... and {len(cars)-10} more cars")
print(f"\n✓ Local images: {local_count}")
print(f"✓ External URLs: {url_count}")
db.conn.close()
