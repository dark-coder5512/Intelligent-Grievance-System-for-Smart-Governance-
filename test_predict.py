import traceback

from app import model, vectorizer, le

text = 'I have an issue with billing statement.'
print('model type:', type(model))
try:
    if hasattr(model, 'named_steps') or hasattr(model, 'steps'):
        pred = model.predict([text])
        probs = model.predict_proba([text])[0]
        # Try to inverse-transform label, fallback to string
        try:
            final_label = le.inverse_transform(pred)[0]
        except Exception:
            final_label = str(pred[0])
        print('pipeline detected; prediction ->', pred, 'mapped ->', final_label, 'probs ->', probs)
    else:
        X = vectorizer.transform([text])
        pred = model.predict(X)
        probs = model.predict_proba(X)[0]
        try:
            final_label = le.inverse_transform(pred)[0]
        except Exception:
            final_label = str(pred[0])
        print('not pipeline; transformed shape', X.shape, 'prediction ->', pred, 'mapped ->', final_label, 'probs ->', probs)
except Exception as e:
    print('ERROR:', type(e), e)
    traceback.print_exc()
