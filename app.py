from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(__name__)

# Load trained model
model = pickle.load(open('model.pkl', 'rb'))

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Get values from form
        values = [float(x) for x in request.form.values()]
        
        # Convert to numpy array
        final_values = np.array(values).reshape(1, -1)
        
        # Make prediction
        prediction = model.predict(final_values)

        # Output result
        if prediction[0] == 1:
            result = "Diabetic"
        else:
            result = "Not Diabetic"

        return render_template('index.html', prediction_text=f'Result: {result}')

    except:
        return render_template('index.html', prediction_text="Error in input")

if __name__ == "__main__":
    app.run(debug=True)