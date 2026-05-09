from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    # Gadgets updated with lowercase .jpg extensions
    gadgets = [
        {"name": "Infinix Note 40", "brand": "Infinix", "price": 379000, "image": "infinix_note_40.jpg"},
        {"name": "Infinix Zero Ultra", "brand": "Infinix", "price": 440000, "image": "infinix_zero_ultra.jpg"},
        {"name": "iPhone17_pro", "brand": "Apple", "price": 2800000, "image": "iphone17_pro.jpg"},
        {"name": "iPhone 17", "brand": "Apple", "price": 2500000, "image": "iphone17.jpg"},
        {"name": "itel Buds", "brand": "itel", "price": 17000, "image": "itel_buds.jpg"},
        {"name": "itel RS4", "brand": "itel", "price": 220000, "image": "itel_rs4.jpg"},
        {"name": "MacBook M2", "brand": "Apple", "price": 1550000, "image": "mackbook_m2.jpg"},
        {"name": "Phantom_V_Fold ", "brand": "Tecno", "price": 1800000, "image": "phantom_v_fold.jpg"},
        {"name": "Google Pixel 9", "brand": "Google", "price": 1500000, "image": "pixel_9.jpg"},
        {"name": "Power Bank", "brand": "New Age", "price": 27500, "image": "powerbank.jpg"},
        {"name": "PlayStation 5", "brand": "Sony", "price": 850000, "image": "ps5.jpg"},
        {"name": "Redmi Buds", "brand": "Xiaomi", "price": 13700, "image": "redmi_buds.jpg"},
        {"name": "Redmi 15", "brand": "Xiaomi", "price": 222000, "image": "redmi15.jpg"},
        {"name": "Samsung A54", "brand": "Samsung", "price": 410000, "image": "samsung_a54.jpg"},
        {"name": "Samsung Galaxy A06", "brand": "Samsung", "price": 146000, "image": "samsung_galaxy_a06.jpg"},
        {"name": "Samsung S26", "brand": "Samsung", "price": 2400000, "image": "samsung_s26.jpg"},
        {"name": "Spacebuds", "brand": "Oraimo", "price": 18800, "image": "spacebuds.jpg"},
        {"name": "Tecno Spark 30", "brand": "Tecno", "price": 275000, "image": "tecno_spark30.jpg"},
        {"name": "Washing Machine", "brand": "Skyrun", "price": 160000, "image": "washing_machine.jpg"},
        {"name": "Watch 5 Lite", "brand": "Oraimo", "price": 24000, "image": "watch5lite.jpg"}
    ]
    return render_template('index.html', store_name="Chijioke Gadgets", products=gadgets)

@app.route('/cart')
def view_cart():
    return render_template('cart.html', store_name="Chijioke Gadgets")

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
