#!/usr/bin/env python3
"""
Plant Disease Classification Training Script
Uses MobileNetV2 architecture with data augmentation for improved accuracy
"""

import os
import numpy as np

# Suppress TensorFlow warnings and disable XLA before importing TensorFlow
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'
os.environ['XLA_FLAGS'] = '--xla_gpu_cuda_data_dir=/usr/lib/nvidia-cuda-toolkit'

import tensorflow as tf

from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras.layers import Dense, GlobalAveragePooling2D, Dropout
from tensorflow.keras.models import Model
from tensorflow.keras.optimizers import Adam
from tensorflow.keras.callbacks import EarlyStopping, ModelCheckpoint, ReduceLROnPlateau
from tensorflow.keras.preprocessing.image import ImageDataGenerator
import matplotlib.pyplot as plt
import json

# Dataset path
DATASET_PATH = '/home/vrishaan/Downloads/New Plant Diseases Dataset(Augmented)'

# Model parameters
IMG_SIZE = (224, 224)  # MobileNetV2 expects 224x224
BATCH_SIZE = 32
EPOCHS = 50
LEARNING_RATE = 0.001

# Disease class labels (same as in predict.py)
CLASS_NAMES = [
    'Apple___Apple_scab',
    'Apple___Black_rot',
    'Apple___Cedar_apple_rust',
    'Apple___healthy',
    'Blueberry___healthy',
    'Cherry_(including_sour)___Powdery_mildew',
    'Cherry_(including_sour)___healthy',
    'Corn_(maize)___Cercospora_leaf_spot Gray_leaf_spot',
    'Corn_(maize)___Common_rust_',
    'Corn_(maize)___Northern_Leaf_Blight',
    'Corn_(maize)___healthy',
    'Grape___Black_rot',
    'Grape___Esca_(Black_Measles)',
    'Grape___Leaf_blight_(Isariopsis_Leaf_Spot)',
    'Grape___healthy',
    'Orange___Haunglongbing_(Citrus_greening)',
    'Peach___Bacterial_spot',
    'Peach___healthy',
    'Pepper,_bell___Bacterial_spot',
    'Pepper,_bell___healthy',
    'Potato___Early_blight',
    'Potato___Late_blight',
    'Potato___healthy',
    'Raspberry___healthy',
    'Soybean___healthy',
    'Squash___Powdery_mildew',
    'Strawberry___Leaf_scorch',
    'Strawberry___healthy',
    'Tomato___Bacterial_spot',
    'Tomato___Early_blight',
    'Tomato___Late_blight',
    'Tomato___Leaf_Mold',
    'Tomato___Septoria_leaf_spot',
    'Tomato___Spider_mites Two-spotted_spider_mite',
    'Tomato___Target_Spot',
    'Tomato___Tomato_Yellow_Leaf_Curl_Virus',
    'Tomato___Tomato_mosaic_virus',
    'Tomato___healthy'
]

def create_data_generators():
    """Create training and validation data generators with augmentation"""
    # Training data generator with augmentation
    train_datagen = ImageDataGenerator(
        rescale=1./255,
        rotation_range=40,
        width_shift_range=0.2,
        height_shift_range=0.2,
        shear_range=0.2,
        zoom_range=0.2,
        horizontal_flip=True,
        fill_mode='nearest'
    )

    # Validation data generator (no augmentation, only rescaling)
    val_datagen = ImageDataGenerator(
        rescale=1./255
    )

    # Training generator
    train_generator = train_datagen.flow_from_directory(
        os.path.join(DATASET_PATH, 'train'),
        target_size=IMG_SIZE,
        batch_size=BATCH_SIZE,
        class_mode='categorical',
        classes=CLASS_NAMES,
        shuffle=True
    )

    # Validation generator
    validation_generator = val_datagen.flow_from_directory(
        os.path.join(DATASET_PATH, 'valid'),
        target_size=IMG_SIZE,
        batch_size=BATCH_SIZE,
        class_mode='categorical',
        classes=CLASS_NAMES,
        shuffle=False
    )

    return train_generator, validation_generator

def build_model(num_classes):
    """Build MobileNetV2 model with custom classification head"""
    # Load MobileNetV2 base model (pre-trained on ImageNet)
    base_model = MobileNetV2(
        weights='imagenet',
        include_top=False,
        input_shape=IMG_SIZE + (3,)
    )

    # Freeze the base model layers
    base_model.trainable = False

    # Add custom classification head
    x = base_model.output
    x = GlobalAveragePooling2D()(x)
    x = Dense(1024, activation='relu')(x)
    x = Dropout(0.5)(x)
    x = Dense(512, activation='relu')(x)
    x = Dropout(0.3)(x)
    predictions = Dense(num_classes, activation='softmax')(x)

    # Create the full model
    model = Model(inputs=base_model.input, outputs=predictions)

    return model, base_model

def fine_tune_model(model, base_model):
    """Unfreeze some layers for fine-tuning"""
    # Unfreeze the last 20 layers of the base model
    for layer in base_model.layers[-20:]:
        layer.trainable = True

    # Recompile with lower learning rate
    model.compile(
        optimizer=Adam(learning_rate=LEARNING_RATE / 10),
        loss='categorical_crossentropy',
        metrics=['accuracy']
    )

    return model

def plot_training_history(history):
    """Plot training and validation accuracy/loss"""
    # Accuracy plot
    plt.figure(figsize=(12, 4))

    plt.subplot(1, 2, 1)
    plt.plot(history.history['accuracy'], label='Training Accuracy')
    plt.plot(history.history['val_accuracy'], label='Validation Accuracy')
    plt.title('Model Accuracy')
    plt.xlabel('Epoch')
    plt.ylabel('Accuracy')
    plt.legend()

    # Loss plot
    plt.subplot(1, 2, 2)
    plt.plot(history.history['loss'], label='Training Loss')
    plt.plot(history.history['val_loss'], label='Validation Loss')
    plt.title('Model Loss')
    plt.xlabel('Epoch')
    plt.ylabel('Loss')
    plt.legend()

    plt.tight_layout()
    plt.savefig('training_history.png')
    plt.show()

def main():
    """Main training function"""
    print("Starting MobileNetV2 training for plant disease classification...")

    # Check if dataset exists
    if not os.path.exists(DATASET_PATH):
        print(f"Dataset not found at {DATASET_PATH}")
        return

    # Create data generators
    print("Creating data generators...")
    train_generator, validation_generator = create_data_generators()

    num_classes = len(CLASS_NAMES)
    print(f"Number of classes: {num_classes}")
    print(f"Training samples: {train_generator.samples}")
    print(f"Validation samples: {validation_generator.samples}")

    # Build model
    print("Building MobileNetV2 model...")
    model, base_model = build_model(num_classes)

    # Compile model
    model.compile(
        optimizer=Adam(learning_rate=LEARNING_RATE),
        loss='categorical_crossentropy',
        metrics=['accuracy']
    )

    # Callbacks
    callbacks = [
        EarlyStopping(
            monitor='val_accuracy',
            patience=10,
            restore_best_weights=True,
            verbose=1
        ),
        ModelCheckpoint(
            'best_model.keras',
            monitor='val_accuracy',
            save_best_only=True,
            verbose=1
        ),
        ReduceLROnPlateau(
            monitor='val_loss',
            factor=0.2,
            patience=5,
            min_lr=1e-6,
            verbose=1
        )
    ]

    # Initial training with frozen base
    print("Starting initial training with frozen base...")
    history1 = model.fit(
        train_generator,
        epochs=EPOCHS // 2,
        validation_data=validation_generator,
        callbacks=callbacks,
        verbose=1
    )

    # Fine-tune the model
    print("Fine-tuning the model...")
    model = fine_tune_model(model, base_model)

    # Continue training with unfrozen layers
    history2 = model.fit(
        train_generator,
        epochs=EPOCHS,
        initial_epoch=len(history1.history['accuracy']),
        validation_data=validation_generator,
        callbacks=callbacks,
        verbose=1
    )

    # Combine histories
    combined_history = {}
    for key in history1.history.keys():
        combined_history[key] = history1.history[key] + history2.history[key]

    # Save the final model
    print("Saving the trained model...")
    model.save('trained_model.keras')

    # Evaluate on validation set
    print("Evaluating on validation set...")
    val_loss, val_accuracy = model.evaluate(validation_generator, verbose=1)
    print(f"Validation Loss: {val_loss:.4f}")
    print(f"Validation Accuracy: {val_accuracy:.4f}")

    # Plot training history
    print("Plotting training history...")
    plot_training_history(type('History', (), combined_history)())

    # Save class names for prediction script
    with open('class_names.json', 'w') as f:
        json.dump(CLASS_NAMES, f)

    print("Training completed successfully!")
    print("Model saved as 'trained_model.keras'")
    print("Class names saved as 'class_names.json'")

if __name__ == '__main__':
    main()
