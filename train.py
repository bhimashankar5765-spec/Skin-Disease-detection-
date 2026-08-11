import os
os.environ["KERAS_BACKEND"] = "jax"
import keras
from keras import layers
import matplotlib.pyplot as plt

# Configuration
BATCH_SIZE = 32
IMG_SIZE = (224, 224)
EPOCHS = 10
DATASET_DIR = "dataset"
TRAIN_DIR = os.path.join(DATASET_DIR, "train")
TEST_DIR = os.path.join(DATASET_DIR, "test")

def main():
    print("Loading datasets...")
    # Check if there's actually data
    train_count = sum([len(files) for r, d, files in os.walk(TRAIN_DIR)])
    if train_count == 0:
        print("Error: No images found in the dataset/train folder!")
        print("Please add images to the class folders before training.")
        return

    train_ds = keras.utils.image_dataset_from_directory(
        TRAIN_DIR,
        shuffle=True,
        batch_size=BATCH_SIZE,
        image_size=IMG_SIZE,
        label_mode='categorical'
    )

    val_ds = keras.utils.image_dataset_from_directory(
        TEST_DIR,
        shuffle=True,
        batch_size=BATCH_SIZE,
        image_size=IMG_SIZE,
        label_mode='categorical'
    )

    class_names = train_ds.class_names
    print(f"Found {len(class_names)} classes: {class_names}")

    # Prefetching for performance
    train_ds = train_ds.prefetch(buffer_size=keras.utils.AUTOTUNE)
    val_ds = val_ds.prefetch(buffer_size=keras.utils.AUTOTUNE)

    # Load existing model to fine tune
    model_path = "skin_disease_model.keras"
    if os.path.exists(model_path):
        print(f"Loading existing model from {model_path} for fine-tuning...")
        model = keras.models.load_model(model_path)
        # Optionally freeze base layers if it's a transfer learning model
        # for layer in model.layers[:-5]:
        #     layer.trainable = False
    else:
        print("Existing model not found, building a new MobileNetV2-based model...")
        base_model = keras.applications.MobileNetV2(
            input_shape=IMG_SIZE + (3,),
            include_top=False,
            weights='imagenet'
        )
        base_model.trainable = False # Freeze base model
        
        inputs = keras.Input(shape=IMG_SIZE + (3,))
        # Preprocessing expected by MobileNetV2
        x = keras.applications.mobilenet_v2.preprocess_input(inputs)
        x = base_model(x, training=False)
        x = layers.GlobalAveragePooling2D()(x)
        x = layers.Dropout(0.2)(x)
        outputs = layers.Dense(len(class_names), activation='softmax')(x)
        model = keras.Model(inputs, outputs)

    model.compile(
        optimizer=keras.optimizers.Adam(1e-4),
        loss="categorical_crossentropy",
        metrics=["accuracy"]
    )

    print("Starting training...")
    history = model.fit(
        train_ds,
        validation_data=val_ds,
        epochs=EPOCHS
    )

    # Save the updated model
    print("Saving trained model...")
    model.save("skin_disease_model_updated.keras")
    print("Training complete. Model saved as 'skin_disease_model_updated.keras'.")

if __name__ == "__main__":
    main()
