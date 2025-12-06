# Image Guide for EZ EV Marketplace

This guide explains what images to add to the `static` folder to make your application look great!

## Required Images

### 1. Hero Background Image
- **Filename**: `hero-bg.jpg`
- **Recommended Size**: 1920x1080px or larger
- **Description**: A beautiful electric vehicle or EV charging station background
- **Usage**: Homepage hero section background

### 2. About Section Image
- **Filename**: `about-ev.jpg`
- **Recommended Size**: 800x600px
- **Description**: An image showcasing electric vehicles or EV technology
- **Usage**: Homepage about section

### 3. Brand Logos
Add logo images for each brand in your database. The naming convention is:
- **Format**: `[brand-name]-logo.jpg`
- **Examples**:
  - `tesla-logo.jpg`
  - `rivian-logo.jpg`
  - `nissan-logo.jpg`
  - `ford-logo.jpg`
- **Recommended Size**: 200x200px (square, transparent background preferred)
- **Usage**: Brand listing page

### 4. Vehicle Images
Add vehicle images for each model. The naming convention is:
- **Format**: `[brand-name]-[model-name].jpg`
- **Examples**:
  - `tesla-model-3.jpg`
  - `tesla-model-y.jpg`
  - `rivian-r1t.jpg`
  - `nissan-leaf.jpg`
  - `ford-f-150-lightning.jpg`
- **Recommended Size**: 800x600px or 1200x800px
- **Usage**: Listing cards on homepage and listings page

## Image Naming Rules

1. Use lowercase letters
2. Replace spaces with hyphens (-)
3. Use `.jpg` extension
4. Examples:
   - "Model 3" → `model-3.jpg`
   - "F-150 Lightning" → `f-150-lightning.jpg`
   - "Tesla" → `tesla-logo.jpg`

## Where to Find Images

You can use:
- Free stock photo sites (Unsplash, Pexels, Pixabay)
- Official brand websites (for logos)
- EV manufacturer websites (for vehicle photos)

## Image Optimization Tips

1. **Compress images** before adding them (use tools like TinyPNG)
2. **Use appropriate sizes** - don't use 4K images for thumbnails
3. **Maintain aspect ratios** for consistent display
4. **Use JPG format** for photos, PNG for logos with transparency

## Fallback Behavior

If an image is missing:
- Vehicle images will show a ⚡ emoji placeholder
- Brand logos will be hidden (not shown)
- The application will still work perfectly without images

## Quick Setup Checklist

- [ ] Add `hero-bg.jpg` for homepage background
- [ ] Add `about-ev.jpg` for about section
- [ ] Add brand logos (e.g., `tesla-logo.jpg`, `rivian-logo.jpg`)
- [ ] Add vehicle images (e.g., `tesla-model-3.jpg`, `nissan-leaf.jpg`)

## Example File Structure

```
static/
├── style.css
├── hero-bg.jpg
├── about-ev.jpg
├── tesla-logo.jpg
├── rivian-logo.jpg
├── nissan-logo.jpg
├── ford-logo.jpg
├── tesla-model-3.jpg
├── tesla-model-y.jpg
├── rivian-r1t.jpg
├── nissan-leaf.jpg
└── ford-f-150-lightning.jpg
```

Happy image adding! 🚗⚡

