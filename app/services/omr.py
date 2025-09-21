import json
from .preprocess import preprocess_image

def load_answer_key(filename, folder_path):
    key_path = f"{folder_path}/{filename}"
    with open(key_path, 'r') as f:
        key = json.load(f)
    return key

def evaluate_sheet(image_path):
    img = preprocess_image(image_path)

    # TODO: Detect sheet version and pick correct answer key file
    answer_key_folder = './answer_keys'
    answer_key = load_answer_key('default_key.json', answer_key_folder)

    # Simulate responses for demo
    responses = [1, 0, 1, 0, 1] * 20

    subjects = ['Math', 'Physics', 'Chemistry', 'Biology', 'GK']
    scores = {subj: 0 for subj in subjects}
    total = 0

    for i, r in enumerate(responses):
        correct = r == answer_key.get(str(i + 1), 0)
        subj = subjects[i // 20]
        if correct:
            scores[subj] += 1
            total += 1

    return {'scores': scores, 'total': total}
