from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
import mysql.connector
from datetime import datetime
import os

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'your-secret-key-change-in-production')

# ------------------------------
# MySQL Database Configuration
# ------------------------------
def get_db_connection():
    return mysql.connector.connect(
        host=os.environ.get('DB_HOST', 'localhost'),
        user=os.environ.get('DB_USER', 'root'),
        password=os.environ.get('DB_PASSWORD', 'Rohan@1998'),
        database=os.environ.get('DB_NAME', 'EZ_EV_Rutgers_Fall_2025')
    )

# ------------------------------
# Homepage Route
# ------------------------------
@app.route('/')
def home():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    # Get statistics for dashboard
    cursor.execute("SELECT COUNT(*) as count FROM ev_models")
    total_models = cursor.fetchone()['count']
    
    cursor.execute("SELECT COUNT(*) as count FROM brands")
    total_brands = cursor.fetchone()['count']
    
    cursor.execute("SELECT COUNT(*) as count FROM listings WHERE available = 1")
    available_listings = cursor.fetchone()['count']
    
    cursor.execute("SELECT COUNT(*) as count FROM customers")
    total_customers = cursor.fetchone()['count']
    
    # Get recent listings with model and brand info
    cursor.execute("""
        SELECT l.*, e.model_name, e.body_type, e.range_miles, e.price,
               b.name as brand_name, d.name as dealer_name
        FROM listings l
        JOIN ev_models e ON l.ev_model_id = e.id
        JOIN brands b ON e.brand_id = b.id
        JOIN dealers d ON l.dealer_id = d.id
        WHERE l.available = 1
        ORDER BY l.created_at DESC
        LIMIT 6
    """)
    recent_listings = cursor.fetchall()
    
    cursor.close()
    conn.close()
    
    return render_template("index.html", 
                         total_models=total_models,
                         total_brands=total_brands,
                         available_listings=available_listings,
                         total_customers=total_customers,
                         recent_listings=recent_listings)

# ------------------------------
# Brands Routes
# ------------------------------
@app.route('/brands')
def brands():
    search = request.args.get('search', '')
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    if search:
        cursor.execute("SELECT * FROM brands WHERE name LIKE %s OR country LIKE %s", 
                      (f'%{search}%', f'%{search}%'))
    else:
        cursor.execute("SELECT * FROM brands ORDER BY name")
    data = cursor.fetchall()
    
    cursor.close()
    conn.close()
    return render_template("brands.html", brands=data, search=search)

@app.route('/brands/add', methods=['GET', 'POST'])
def add_brand():
    if request.method == 'POST':
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO brands (name, country, founded_year) VALUES (%s, %s, %s)",
                      (request.form['name'], request.form['country'], request.form['founded_year']))
        conn.commit()
        cursor.close()
        conn.close()
        flash('Brand added successfully!', 'success')
        return redirect(url_for('brands'))
    return render_template("add_brand.html")

@app.route('/brands/delete/<int:id>')
def delete_brand(id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM brands WHERE id = %s", (id,))
    conn.commit()
    cursor.close()
    conn.close()
    flash('Brand deleted successfully!', 'success')
    return redirect(url_for('brands'))

# ------------------------------
# EV Models Routes
# ------------------------------
@app.route('/ev_models')
def ev_models():
    search = request.args.get('search', '')
    brand_filter = request.args.get('brand', '')
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    query = """
        SELECT e.*, b.name as brand_name, b.country
        FROM ev_models e
        JOIN brands b ON e.brand_id = b.id
        WHERE 1=1
    """
    params = []
    
    if search:
        query += " AND (e.model_name LIKE %s OR e.body_type LIKE %s)"
        params.extend([f'%{search}%', f'%{search}%'])
    
    if brand_filter:
        query += " AND b.id = %s"
        params.append(brand_filter)
    
    query += " ORDER BY e.model_name"
    cursor.execute(query, params)
    data = cursor.fetchall()
    
    # Get brands for filter dropdown
    cursor.execute("SELECT * FROM brands ORDER BY name")
    brands = cursor.fetchall()
    
    cursor.close()
    conn.close()
    return render_template("ev_models.html", ev_models=data, brands=brands, search=search, brand_filter=brand_filter)

@app.route('/ev_models/add', methods=['GET', 'POST'])
def add_ev_model():
    if request.method == 'POST':
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO ev_models (brand_id, model_name, body_type, price, battery_capacity, 
                                 range_miles, charging_time_level1, charging_time_level2, 
                                 charging_time_dc, safety_rating)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """, (request.form['brand_id'], request.form['model_name'], request.form['body_type'],
              request.form['price'], request.form['battery_capacity'], request.form['range_miles'],
              request.form['charging_time_level1'], request.form['charging_time_level2'],
              request.form['charging_time_dc'], request.form['safety_rating']))
        conn.commit()
        cursor.close()
        conn.close()
        flash('EV Model added successfully!', 'success')
        return redirect(url_for('ev_models'))
    
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM brands ORDER BY name")
    brands = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template("add_ev_model.html", brands=brands)

@app.route('/ev_models/delete/<int:id>')
def delete_ev_model(id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM ev_models WHERE id = %s", (id,))
    conn.commit()
    cursor.close()
    conn.close()
    flash('EV Model deleted successfully!', 'success')
    return redirect(url_for('ev_models'))

# ------------------------------
# Listings Routes
# ------------------------------
@app.route('/listings')
def listings():
    search = request.args.get('search', '')
    min_price = request.args.get('min_price', '')
    max_price = request.args.get('max_price', '')
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    query = """
        SELECT l.*, e.model_name, e.body_type, e.range_miles, e.battery_capacity,
               b.name as brand_name, d.name as dealer_name, d.phone as dealer_phone,
               d.address as dealer_address
        FROM listings l
        JOIN ev_models e ON l.ev_model_id = e.id
        JOIN brands b ON e.brand_id = b.id
        JOIN dealers d ON l.dealer_id = d.id
        WHERE 1=1
    """
    params = []
    
    if search:
        query += " AND (e.model_name LIKE %s OR b.name LIKE %s OR d.name LIKE %s)"
        params.extend([f'%{search}%', f'%{search}%', f'%{search}%'])
    
    if min_price:
        query += " AND l.dealer_price >= %s"
        params.append(min_price)
    
    if max_price:
        query += " AND l.dealer_price <= %s"
        params.append(max_price)
    
    query += " ORDER BY l.created_at DESC"
    cursor.execute(query, params)
    data = cursor.fetchall()
    
    cursor.close()
    conn.close()
    return render_template("listings.html", listings=data, search=search, 
                         min_price=min_price, max_price=max_price)

@app.route('/listings/add', methods=['GET', 'POST'])
def add_listing():
    if request.method == 'POST':
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO listings (dealer_id, ev_model_id, production_year, mileage, 
                                vehicle_condition, dealer_price, msrp, available)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """, (request.form['dealer_id'], request.form['ev_model_id'], 
              request.form['production_year'], request.form['mileage'],
              request.form['vehicle_condition'], request.form['dealer_price'],
              request.form['msrp'], request.form.get('available', 0)))
        conn.commit()
        cursor.close()
        conn.close()
        flash('Listing added successfully!', 'success')
        return redirect(url_for('listings'))
    
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM dealers ORDER BY name")
    dealers = cursor.fetchall()
    cursor.execute("SELECT e.*, b.name as brand_name FROM ev_models e JOIN brands b ON e.brand_id = b.id ORDER BY b.name, e.model_name")
    ev_models = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template("add_listing.html", dealers=dealers, ev_models=ev_models)

@app.route('/listings/delete/<int:id>')
def delete_listing(id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM listings WHERE id = %s", (id,))
    conn.commit()
    cursor.close()
    conn.close()
    flash('Listing deleted successfully!', 'success')
    return redirect(url_for('listings'))

# ------------------------------
# Customers Routes
# ------------------------------
@app.route('/customers')
def customers():
    search = request.args.get('search', '')
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    if search:
        cursor.execute("SELECT * FROM customers WHERE name LIKE %s OR email LIKE %s OR zip_code LIKE %s",
                      (f'%{search}%', f'%{search}%', f'%{search}%'))
    else:
        cursor.execute("SELECT * FROM customers ORDER BY created_at DESC")
    data = cursor.fetchall()
    
    cursor.close()
    conn.close()
    return render_template("customers.html", customers=data, search=search)

@app.route('/customers/add', methods=['GET', 'POST'])
def add_customer():
    if request.method == 'POST':
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO customers (name, email, password, zip_code) VALUES (%s, %s, %s, %s)",
                      (request.form['name'], request.form['email'], request.form['password'], request.form['zip_code']))
        conn.commit()
        cursor.close()
        conn.close()
        flash('Customer added successfully!', 'success')
        return redirect(url_for('customers'))
    return render_template("add_customer.html")

# ------------------------------
# Dealers Routes
# ------------------------------
@app.route('/dealers')
def dealers():
    search = request.args.get('search', '')
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    if search:
        cursor.execute("SELECT * FROM dealers WHERE name LIKE %s OR email LIKE %s OR zip_code LIKE %s",
                      (f'%{search}%', f'%{search}%', f'%{search}%'))
    else:
        cursor.execute("SELECT * FROM dealers ORDER BY name")
    data = cursor.fetchall()
    
    cursor.close()
    conn.close()
    return render_template("dealers.html", dealers=data, search=search)

@app.route('/dealers/add', methods=['GET', 'POST'])
def add_dealer():
    if request.method == 'POST':
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO dealers (name, email, phone, address, zip_code, verified)
            VALUES (%s, %s, %s, %s, %s, %s)
        """, (request.form['name'], request.form['email'], request.form['phone'],
              request.form['address'], request.form['zip_code'], request.form.get('verified', 0)))
        conn.commit()
        cursor.close()
        conn.close()
        flash('Dealer added successfully!', 'success')
        return redirect(url_for('dealers'))
    return render_template("add_dealer.html")

# ------------------------------
# Reviews Routes
# ------------------------------
@app.route('/reviews')
def reviews():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("""
        SELECT r.*, c.name as customer_name, e.model_name, b.name as brand_name
        FROM reviews r
        JOIN customers c ON r.customer_id = c.id
        JOIN ev_models e ON r.ev_model_id = e.id
        JOIN brands b ON e.brand_id = b.id
        ORDER BY r.created_at DESC
    """)
    data = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template("reviews.html", reviews=data)

@app.route('/reviews/add', methods=['GET', 'POST'])
def add_review():
    if request.method == 'POST':
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO reviews (customer_id, ev_model_id, rating, comment) VALUES (%s, %s, %s, %s)",
                      (request.form['customer_id'], request.form['ev_model_id'], 
                       request.form['rating'], request.form['comment']))
        conn.commit()
        cursor.close()
        conn.close()
        flash('Review added successfully!', 'success')
        return redirect(url_for('reviews'))
    
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM customers ORDER BY name")
    customers = cursor.fetchall()
    cursor.execute("SELECT e.*, b.name as brand_name FROM ev_models e JOIN brands b ON e.brand_id = b.id ORDER BY b.name, e.model_name")
    ev_models = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template("add_review.html", customers=customers, ev_models=ev_models)

# ------------------------------
# Other Routes
# ------------------------------
@app.route('/charging_options')
def charging_options():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("""
        SELECT c.*, e.model_name, b.name as brand_name
        FROM charging_options c
        JOIN ev_models e ON c.ev_model_id = e.id
        JOIN brands b ON e.brand_id = b.id
        ORDER BY e.model_name
    """)
    data = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template("charging_options.html", charging_options=data)

@app.route('/favorites')
def favorites():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("""
        SELECT f.*, c.name as customer_name, e.model_name, b.name as brand_name
        FROM favorites f
        JOIN customers c ON f.customer_id = c.id
        JOIN ev_models e ON f.ev_model_id = e.id
        JOIN brands b ON e.brand_id = b.id
        ORDER BY f.created_at DESC
    """)
    data = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template("favorites.html", favorites=data)

@app.route('/incentives')
def incentives():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("""
        SELECT i.*, e.model_name, b.name as brand_name
        FROM incentives i
        JOIN ev_models e ON i.ev_model_id = e.id
        JOIN brands b ON e.brand_id = b.id
        ORDER BY e.model_name
    """)
    data = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template("incentives.html", incentives=data)

@app.route('/test_drives')
def test_drives():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("""
        SELECT t.*, c.name as customer_name, d.name as dealer_name, 
               e.model_name, b.name as brand_name
        FROM test_drives t
        JOIN customers c ON t.customer_id = c.id
        JOIN dealers d ON t.dealer_id = d.id
        JOIN ev_models e ON t.ev_model_id = e.id
        JOIN brands b ON e.brand_id = b.id
        ORDER BY t.preferred_date DESC
    """)
    data = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template("test_drives.html", test_drives=data)

@app.route('/comparison')
def comparison():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("""
        SELECT c.*, 
               cust.name as customer_name,
               e1.model_name as ev1_name, b1.name as ev1_brand,
               e2.model_name as ev2_name, b2.name as ev2_brand,
               e3.model_name as ev3_name, b3.name as ev3_brand,
               e4.model_name as ev4_name, b4.name as ev4_brand
        FROM comparison c
        JOIN customers cust ON c.customer_id = cust.id
        LEFT JOIN ev_models e1 ON c.ev1_id = e1.id
        LEFT JOIN brands b1 ON e1.brand_id = b1.id
        LEFT JOIN ev_models e2 ON c.ev2_id = e2.id
        LEFT JOIN brands b2 ON e2.brand_id = b2.id
        LEFT JOIN ev_models e3 ON c.ev3_id = e3.id
        LEFT JOIN brands b3 ON e3.brand_id = b3.id
        LEFT JOIN ev_models e4 ON c.ev4_id = e4.id
        LEFT JOIN brands b4 ON e4.brand_id = b4.id
        ORDER BY c.created_at DESC
    """)
    data = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template("comparison.html", comparison=data)

# ------------------------------
# Run the Flask App
# ------------------------------
if __name__ == '__main__':
    app.run(debug=True)
