"""MobileNetV2 transfer-learning pipeline. Dataset: data/images/<class>/*.jpg."""
from pathlib import Path

CLASSES = ['Rice Straw','Wheat Straw','Corn Husk','Sugarcane Bagasse','Cotton Stalk','Mustard Residue','Maize Stalk']

def train(data_dir='data/images', epochs=20):
    import tensorflow as tf
    train_ds = tf.keras.utils.image_dataset_from_directory(data_dir, validation_split=.2, subset='training', seed=42, image_size=(224,224), batch_size=32)
    val_ds = tf.keras.utils.image_dataset_from_directory(data_dir, validation_split=.2, subset='validation', seed=42, image_size=(224,224), batch_size=32)
    base = tf.keras.applications.MobileNetV2(include_top=False, weights='imagenet', input_shape=(224,224,3)); base.trainable=False
    inputs=tf.keras.Input((224,224,3)); x=tf.keras.applications.mobilenet_v2.preprocess_input(inputs); x=base(x,training=False); x=tf.keras.layers.GlobalAveragePooling2D()(x); x=tf.keras.layers.Dropout(.25)(x); outputs=tf.keras.layers.Dense(len(CLASSES),activation='softmax')(x)
    model=tf.keras.Model(inputs,outputs); model.compile('adam','sparse_categorical_crossentropy',metrics=['accuracy']); model.fit(train_ds,validation_data=val_ds,epochs=epochs)
    Path('models').mkdir(exist_ok=True); model.export('models/waste_classifier'); converter=tf.lite.TFLiteConverter.from_saved_model('models/waste_classifier'); Path('models/waste_classifier.tflite').write_bytes(converter.convert())

if __name__=='__main__': train()
