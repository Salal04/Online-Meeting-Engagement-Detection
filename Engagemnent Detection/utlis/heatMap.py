import tensorflow as tf
from tensorflow.keras.applications import EfficientNetV2L
from tensorflow.keras.applications.efficientnet_v2 import preprocess_input
import cv2
import numpy as np
import matplotlib.pyplot as plt

feature_extractor = EfficientNetV2L(
    weights="imagenet",
    include_top=False,
    pooling="avg"
)

feature_extractor.trainable = False

def heatMap(faces):


    img = faces[0]
    img = tf.expand_dims(img, axis=0)
    orig = img.numpy().copy()


    def grad_cam(model, img, layer_name, class_idx=0):
        grad_model = tf.keras.models.Model(
            inputs=model.input,
            outputs=[model.get_layer(layer_name).output, model.output]
        )

        with tf.GradientTape() as tape:
            conv_out, preds = grad_model(img)
            loss = preds[:, class_idx]

        grads = tape.gradient(loss, conv_out)
        weights = tf.reduce_mean(grads, axis=(1, 2))

        cam = tf.reduce_sum(weights[:, None, None, :] * conv_out, axis=-1)
        cam = tf.maximum(cam, 0)
        cam = cam / (tf.reduce_max(cam) + 1e-8)

        return cam[0].numpy()


    cam = grad_cam(
        model=feature_extractor,
        img=img,
        layer_name="top_conv",
        class_idx=0
    )


    heatmap = cv2.resize(cam, (480,480))
    heatmap = np.uint8(255 * heatmap)
    heatmap = cv2.applyColorMap(heatmap, cv2.COLORMAP_JET)
    orig = orig / 255.0
    overlay = 0.4 * heatmap[...,::-1] / 255.0 + orig
    plt.figure(figsize=(4,4))
    plt.imshow(overlay[0])
    plt.axis("off")
    plt.show()