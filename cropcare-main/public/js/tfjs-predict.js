// Client-side TensorFlow.js Plant Disease Prediction
let model = null;
let classNames = [];

// Load the TensorFlow.js model
async function loadModel() {
    try {
        console.log('Loading TensorFlow.js model...');
        model = await tf.loadLayersModel('/model/model.json');
        console.log('Model loaded successfully!');

        // Load class names
        const response = await fetch('/model/class_indices.json');
        const classIndices = await response.json();
        classNames = Object.values(classIndices);
        console.log('Class names loaded:', classNames.length, 'classes');

        return true;
    } catch (error) {
        console.error('Error loading model:', error);
        return false;
    }
}

// Preprocess image for prediction
function preprocessImage(imageElement) {
    return tf.tidy(() => {
        // Convert image to tensor
        let tensor = tf.browser.fromPixels(imageElement);

        // Resize to 224x224
        tensor = tf.image.resizeBilinear(tensor, [224, 224]);

        // Normalize to [0, 1]
        tensor = tensor.div(255.0);

        // Add batch dimension
        tensor = tensor.expandDims(0);

        return tensor;
    });
}

// Make prediction
async function predictDisease(imageElement) {
    if (!model) {
        throw new Error('Model not loaded');
    }

    try {
        // Preprocess image
        const preprocessed = preprocessImage(imageElement);

        // Make prediction
        const predictions = await model.predict(preprocessed).data();

        // Clean up tensor
        preprocessed.dispose();

        // Get top 5 predictions
        const top5 = Array.from(predictions)
            .map((prob, index) => ({
                class: classNames[index],
                confidence: prob
            }))
            .sort((a, b) => b.confidence - a.confidence)
            .slice(0, 5);

        // Get top prediction
        const topPrediction = top5[0];
        const parts = topPrediction.class.split('___');
        const crop = parts[0].replace(/_/g, ' ');
        const disease = parts[1] ? parts[1].replace(/_/g, ' ') : 'Unknown';

        return {
            success: true,
            prediction: {
                crop: crop,
                disease: disease,
                full_class: topPrediction.class,
                confidence: topPrediction.confidence,
                confidence_percentage: `${(topPrediction.confidence * 100).toFixed(2)}%`
            },
            top_predictions: top5
        };
    } catch (error) {
        console.error('Prediction error:', error);
        return {
            success: false,
            error: error.message
        };
    }
}

// Initialize model on page load
document.addEventListener('DOMContentLoaded', async () => {
    console.log('Initializing TensorFlow.js...');
    await loadModel();
});
