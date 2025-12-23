"""
Script to update car images in the database
Matches local images and adds URLs for others
"""

from database import Database

def update_car_images():
    db = Database()
    
    # Define image mappings - local images we have
    local_images = {
        ('Audi', 'A4'): '/static/images/cars/audi a4.jpg',
        ('BMW', 'X5'): '/static/images/cars/bmw x5.jpg',
        ('Ford', 'Mustang'): '/static/images/cars/ford mustang.jpg',
        ('Honda', 'Civic'): '/static/images/cars/honda civic.jpg',
        ('Hyundai', 'Elantra'): '/static/images/cars/hyundai elentra.jpg',
        ('Mercedes', 'C-Class'): '/static/images/cars/mercedez c class.jpg',
        ('Tesla', 'Model 3'): '/static/images/cars/tesla model 3.jpg',
    }
    
    # Default image URLs for cars without local images
    default_urls = {
        ('Toyota', 'Camry'): 'https://images.unsplash.com/photo-1621007947382-bb3c3994e3fb?w=400',
        ('Nissan', 'Altima'): 'https://images.unsplash.com/photo-1623869675781-80aa31baa6e6?w=400',
        ('Chevrolet', 'Malibu'): 'https://images.unsplash.com/photo-1552519507-da3b142c6e3d?w=400',
        ('Holden', 'Y'): 'https://images.unsplash.com/photo-1583121274602-3e2820c69888?w=400',
        ('Bmw', 'X5'): '/static/images/cars/bmw x5.jpg',  # Fix BMW path
    }
    
    # Get all cars
    cars = db.get_all_cars()
    updated_count = 0
    
    for car in cars:
        car_id = car[0]
        brand = car[1]
        model = car[2]
        year = car[3]
        price = car[4]
        color = car[5]
        quantity = car[6]
        
        # Normalize brand and model for matching (case-insensitive)
        brand_normalized = brand.title()
        model_normalized = model.title()
        
        # Check if we have a local image
        image_url = None
        for (img_brand, img_model), img_path in local_images.items():
            if brand_normalized == img_brand and model_normalized == img_model:
                image_url = img_path
                break
        
        # If no local image, check default URLs
        if not image_url:
            for (url_brand, url_model), url_path in default_urls.items():
                if brand_normalized == url_brand and model_normalized == url_model:
                    image_url = url_path
                    break
        
        # Update car with image URL
        if image_url:
            success, message = db.update_car(car_id, brand, model, year, price, color, quantity, image_url)
            if success:
                print(f"✓ Updated {brand} {model} (ID: {car_id}) with image: {image_url}")
                updated_count += 1
            else:
                print(f"✗ Failed to update {brand} {model} (ID: {car_id}): {message}")
    
    print(f"\n✓ Successfully updated {updated_count} cars with images!")
    db.conn.close()

if __name__ == "__main__":
    update_car_images()
