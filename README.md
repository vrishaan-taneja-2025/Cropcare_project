# CropCare - AI-Powered Plant Disease Detection

A comprehensive web application for detecting and managing crop diseases using deep learning.

## Features

- 🌱 **AI Disease Detection**: Upload plant images to detect diseases using a trained TensorFlow model
- 📊 **Confidence Scoring**: Get prediction confidence scores and top 5 alternative predictions
- 🔍 **Disease Database**: Browse and search through common crop diseases
- 📝 **Disease Management**: Add new disease information to the database
- 🎨 **Modern UI**: Beautiful, responsive interface with smooth animations

## Supported Crops & Diseases

The AI model can detect 38 different plant conditions across multiple crops including:
- Apple (Scab, Black rot, Cedar apple rust, Healthy)
- Tomato (Bacterial spot, Early blight, Late blight, Leaf Mold, and more)
- Corn (Cercospora leaf spot, Common rust, Northern Leaf Blight, Healthy)
- Grape, Peach, Pepper, Potato, Strawberry, and more

## Setup Instructions

### Prerequisites

- Node.js (v14 or higher)
- Python 3.8 or higher
- npm or yarn

### Installation

1. **Install Node.js dependencies:**
   ```bash
   npm install
   ```

2. **Install Python dependencies:**
   ```bash
   pip3 install -r requirements.txt
   ```

3. **Set up the database:**
   ```bash
   npx prisma generate
   npx prisma db push
   ```

4. **Ensure the trained model is in place:**
   - The `trained_model.keras` file should be in the root directory
   - This is the pre-trained TensorFlow model for disease detection

### Running the Application

1. **Start the server:**
   ```bash
   npm start
   ```
   
   Or for development with auto-reload:
   ```bash
   npm run dev
   ```

2. **Open your browser:**
   Navigate to `http://localhost:3000`

## Usage

### Disease Detection

1. Click on the **AI Disease Detection** section
2. Upload an image by:
   - Clicking "Choose Image" button
   - Dragging and dropping an image
3. Click "Analyze Image" to get predictions
4. View results including:
   - Detected crop type
   - Disease name
   - Confidence score
   - Top 5 alternative predictions

### Supported Image Formats

- JPEG/JPG
- PNG
- GIF
- BMP
- Maximum file size: 10MB

## Project Structure

```
cropcare-main/
├── public/
│   ├── css/
│   │   ├── style.css          # Main styles
│   │   └── predict.css        # Prediction feature styles
│   ├── js/
│   │   ├── app.js            # Main application logic
│   │   ├── additup.js        # Additional utilities
│   │   └── predict.js        # Prediction feature logic
│   └── index.html            # Main HTML file
├── prisma/                   # Database schema and migrations
├── uploads/                  # Temporary upload directory
├── server.js                 # Express server
├── predict.py               # Python prediction service
├── trained_model.keras      # TensorFlow model
├── package.json            # Node.js dependencies
└── requirements.txt        # Python dependencies
```

## API Endpoints

### GET /api/diseases
Fetch all diseases from the database

### GET /api/diseases/:id
Fetch a specific disease by ID

### POST /api/diseases
Add a new disease to the database

### POST /api/predict
Upload an image for disease prediction
- Accepts: multipart/form-data with 'image' field
- Returns: JSON with prediction results

### GET /api/health
Check server and database health

## Technologies Used

### Frontend
- HTML5, CSS3, JavaScript
- Font Awesome icons
- Modern CSS animations and gradients

### Backend
- Node.js with Express
- Multer for file uploads
- Prisma ORM for database

### AI/ML
- TensorFlow/Keras
- Python 3
- PIL (Pillow) for image processing
- NumPy for numerical operations

## Model Information

The disease detection model is a deep learning model trained on plant disease images. It uses:
- Input size: 224x224 RGB images
- Output: 38 classes (different crop-disease combinations)
- Preprocessing: Image normalization (0-1 range)
- Prediction: Softmax activation with argmax for final class

## Contributing

Feel free to submit issues and enhancement requests!

## License

This project is licensed under the MIT License.

## Support

For questions or issues, contact: support@cropcare.com

---

**Note**: Make sure you have the trained model file (`trained_model.keras`) in the root directory before running the application.
