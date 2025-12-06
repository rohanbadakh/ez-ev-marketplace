# EZ EV Marketplace - Flask Application

An interactive web application for managing an Electric Vehicle marketplace database, built with Flask and MySQL.

## Features

- 🏠 **Interactive Dashboard** - View statistics and featured listings
- 🔍 **Search & Filter** - Search across brands, models, listings, customers, and dealers
- ➕ **CRUD Operations** - Add, view, and delete records for all entities
- 📊 **Data Visualization** - Beautiful tables and cards displaying related data
- 🎨 **Modern UI** - Responsive design with gradient backgrounds and smooth animations

## Database Setup

1. Make sure MySQL is installed and running
2. Run the provided SQL script to create the database and tables:
   ```sql
   -- Execute the SQL script provided to create:
   -- Database: EZ_EV_Rutgers_Fall_2025
   -- Tables: customers, dealers, brands, ev_models, listings, etc.
   ```

## Installation

1. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Add images to the `static` folder (optional but recommended):
   - See `static/IMAGE_GUIDE.md` for detailed instructions
   - Add vehicle images, brand logos, and background images
   - The app will work without images but looks much better with them!

3. Update database credentials in `app.py`:
   ```python
   conn = mysql.connector.connect(
       host="localhost",
       user="root",              # Your MySQL username
       password="Rohan@1998",    # Your MySQL password
       database="EZ_EV_Rutgers_Fall_2025"
   )
   ```

## Running the Application

1. Start the Flask development server:
   ```bash
   python app.py
   ```

2. Open your browser and navigate to:
   ```
   http://localhost:5000
   ```

## Application Routes

- `/` - Homepage with dashboard and featured listings
- `/brands` - View and manage EV brands
- `/ev_models` - Browse EV models with search and filter
- `/listings` - View vehicle listings with price filters
- `/customers` - Manage customer records
- `/dealers` - View dealer information
- `/reviews` - Read customer reviews
- `/incentives` - View rebates and incentives
- `/test_drives` - Track test drive requests
- `/favorites` - Customer favorite vehicles
- `/comparison` - Vehicle comparison lists
- `/charging_options` - Charging specifications

## Features by Page

### Homepage
- Statistics dashboard (total models, brands, listings, customers)
- Featured listings with vehicle details
- Quick navigation to key sections

### EV Models
- Search by model name or body type
- Filter by brand
- View detailed specifications
- Add new models
- Delete models

### Listings
- Search by model, brand, or dealer
- Filter by price range
- View pricing, mileage, condition
- Card-based layout for easy browsing

### Brands
- Search brands by name or country
- Add new brands
- View brand information

### Customers & Dealers
- Search functionality
- Add new records
- View contact information

### Reviews
- View customer ratings and comments
- Add new reviews
- Color-coded rating badges

## Project Information

- **Project**: EZ EV Marketplace
- **Institution**: Rutgers University
- **Semester**: Fall 2025
- **Team**: Team 8

## Technologies Used

- **Backend**: Flask (Python)
- **Database**: MySQL
- **Frontend**: HTML, CSS, Jinja2 Templates
- **Styling**: Custom CSS with modern gradients and animations

## 🚀 Deployment (Free Hosting)

This application is ready for free hosting! See detailed guides:

- **Quick Start:** See `README_DEPLOYMENT.md` for fast deployment steps
- **Full Guide:** See `DEPLOYMENT_GUIDE.md` for comprehensive instructions

### Recommended Free Hosting:
1. **Render** - Easiest, free PostgreSQL database included
2. **PythonAnywhere** - Simple setup, free MySQL included
3. **Railway** - Modern platform, $5 monthly credit

### Pre-Deployment:
- ✅ Code uses environment variables for database credentials
- ✅ `Procfile` included for deployment
- ✅ `requirements.txt` includes all dependencies
- ✅ `.gitignore` configured

**Your app will be live at:** `https://your-app-name.onrender.com` (or similar)

## Notes

- The application uses MySQL connector for database operations
- All forms include validation
- Delete operations require confirmation
- Search is case-insensitive and supports partial matches
- The UI is fully responsive and works on mobile devices
- **Database credentials** are now configured via environment variables (secure for deployment)
- **Images**: Add JPG images to the `static` folder following the naming convention in `IMAGE_GUIDE.md`
  - Vehicle images: `[brand]-[model].jpg` (e.g., `tesla-model-3.jpg`)
  - Brand logos: `[brand]-logo.jpg` (e.g., `tesla-logo.jpg`)
  - Background: `hero-bg.jpg` and `about-ev.jpg`

