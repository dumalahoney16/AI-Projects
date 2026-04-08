import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense,Conv2D,MaxPooling2D,Flattern
from tensorflow.keras.preprocessing.image import ImageDataGenerator


IMG_SIZE =64
BATCH_SIZE=32


train_path=""
test_path=""

train_path=ImageDataGenerator(rescale=1./255).flow_from_directory(
train_path,
target_size=(IMG_SIZE,IMG_SIZE),
batch_size=BATCH_SIZE,
class_mode='binary',
)
test_path=ImageDataGenerator(rescale=1./255).flow_from_directory(
train_path,
target_size=(IMG_SIZE,IMG_SIZE),
batch_size=BATCH_SIZE,
class_mode='binary',
)

model=Sequential([
Conv2D(32(3,3), activation="relu",input_shape(
MaxPooling2D(2,2)
Conv2D(64,(3,3),activation="relu"),
MaxPooling2D(2,2)
Flattern(),
Dense(128 , activation="relu"),//neurans//relu works for classification 
Dense(1, activation="sigmoid")
])

model.commpile(Optimizer='adam',loss='binary_crossentrophy',metrices=['accuracy '])
model.fit(train_data,epoch=5,validation_data=val_data)
model.save("pneumonia.h5")
