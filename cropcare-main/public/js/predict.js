// Disease Prediction Functionality
document.addEventListener('DOMContentLoaded', function () {
    const uploadSection = document.getElementById('uploadSection');
    const imageUpload = document.getElementById('imageUpload');
    const uploadBtn = document.getElementById('uploadBtn');
    const previewContainer = document.getElementById('previewContainer');
    const imagePreview = document.getElementById('imagePreview');
    const predictBtn = document.getElementById('predictBtn');
    const predictionResult = document.getElementById('predictionResult');
    const loadingSpinner = document.getElementById('loadingSpinner');

    let selectedFile = null;

    // Handle file selection
    uploadBtn.addEventListener('click', () => {
        imageUpload.click();
    });

    imageUpload.addEventListener('change', (e) => {
        const file = e.target.files[0];
        if (file) {
            selectedFile = file;
            displayImagePreview(file);
        }
    });

    // Drag and drop functionality
    const dropZone = document.querySelector('.upload-area');

    dropZone.addEventListener('dragover', (e) => {
        e.preventDefault();
        dropZone.classList.add('drag-over');
    });

    dropZone.addEventListener('dragleave', () => {
        dropZone.classList.remove('drag-over');
    });

    dropZone.addEventListener('drop', (e) => {
        e.preventDefault();
        dropZone.classList.remove('drag-over');

        const file = e.dataTransfer.files[0];
        if (file && file.type.startsWith('image/')) {
            selectedFile = file;
            imageUpload.files = e.dataTransfer.files;
            displayImagePreview(file);
        }
    });

    // Display image preview
    function displayImagePreview(file) {
        const reader = new FileReader();
        reader.onload = (e) => {
            imagePreview.src = e.target.result;
            previewContainer.style.display = 'block';
            predictionResult.style.display = 'none';
        };
        reader.readAsDataURL(file);
    }

    // Handle prediction
    predictBtn.addEventListener('click', async () => {
        if (!selectedFile) {
            showError('Please select an image first');
            return;
        }

        // Show loading state
        loadingSpinner.style.display = 'flex';
        predictionResult.style.display = 'none';
        predictBtn.disabled = true;

        try {
            // Use client-side TensorFlow.js prediction
            const result = await predictDisease(imagePreview);

            if (result.success) {
                displayPredictionResult(result);
            } else {
                showError(result.error || 'Prediction failed');
            }
        } catch (error) {
            console.error('Prediction error:', error);
            showError('Prediction error: ' + error.message);
        } finally {
            loadingSpinner.style.display = 'none';
            predictBtn.disabled = false;
        }
    });

    // Display prediction results
    function displayPredictionResult(result) {
        const { prediction, top_predictions } = result;

        // Update main prediction
        const predictedCropEl = document.getElementById('predictedCrop');
        if (predictedCropEl) predictedCropEl.textContent = prediction.crop;

        const predictedDiseaseEl = document.getElementById('predictedDisease');
        if (predictedDiseaseEl) predictedDiseaseEl.textContent = prediction.disease;

        const confidenceScoreEl = document.getElementById('confidenceScore');
        if (confidenceScoreEl) confidenceScoreEl.textContent = prediction.confidence_percentage;

        // Set confidence bar width
        const confidenceBar = document.querySelector('.confidence-bar-fill');
        if (confidenceBar) {
            confidenceBar.style.width = prediction.confidence_percentage;

            // Set color based on confidence level
            const confidence = prediction.confidence;
            if (confidence >= 0.8) {
                confidenceBar.style.background = 'linear-gradient(90deg, #27ae60, #2ecc71)';
            } else if (confidence >= 0.6) {
                confidenceBar.style.background = 'linear-gradient(90deg, #f39c12, #f1c40f)';
            } else {
                confidenceBar.style.background = 'linear-gradient(90deg, #e74c3c, #c0392b)';
            }
        }

        // Display top 5 predictions
        const topPredictionsList = document.getElementById('topPredictionsList');
        if (topPredictionsList) {
            topPredictionsList.innerHTML = '';

            top_predictions.forEach((pred, index) => {
                const parts = pred.class.split('___');
                const crop = parts[0].replace(/_/g, ' ');
                const disease = parts[1] ? parts[1].replace(/_/g, ' ') : 'Unknown';
                const percentage = (pred.confidence * 100).toFixed(2);

                const predItem = document.createElement('div');
                predItem.className = 'prediction-item';
                predItem.innerHTML = `
                    <div class="prediction-rank">${index + 1}</div>
                    <div class="prediction-details">
                        <div class="prediction-name">${crop} - ${disease}</div>
                        <div class="prediction-confidence-bar">
                            <div class="prediction-confidence-fill" style="width: ${percentage}%"></div>
                        </div>
                    </div>
                    <div class="prediction-percentage">${percentage}%</div>
                `;
                topPredictionsList.appendChild(predItem);
            });
        }

        // Show result section
        predictionResult.style.display = 'block';

        // Smooth scroll to results
        predictionResult.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    }

    // Show error message
    function showError(message) {
        predictionResult.innerHTML = `
            <div class="error-message">
                <i class="fas fa-exclamation-circle"></i>
                <p>${message}</p>
            </div>
        `;
        predictionResult.style.display = 'block';
    }

    // Reset functionality
    const resetBtn = document.getElementById('resetBtn');
    if (resetBtn) {
        resetBtn.addEventListener('click', () => {
            selectedFile = null;
            imageUpload.value = '';
            previewContainer.style.display = 'none';
            predictionResult.style.display = 'none';
            imagePreview.src = '';
        });
    }
});
