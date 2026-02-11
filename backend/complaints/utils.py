import random

def predict_text_category(description):
    categories = ['Hardware', 'Software', 'Network']
    predicted = random.choice(categories)
    confidence = round(random.uniform(0.5, 0.99), 2)
    return predicted, confidence
def predict_image_category(photo):
    categories = ['Hardware', 'Software', 'Network']
    predicted = random.choice(categories)
    confidence = round(random.uniform(0.5, 0.99), 2)
    return predicted, confidence

def combine_predictions(text_pred, text_conf, image_pred, image_conf):
    if text_conf >= image_conf:
        return text_pred, text_conf
    else:
        return image_pred, image_conf
