from flask import Flask, render_template, request, jsonify
import pandas as pd
import joblib
from transformers import AutoTokenizer, AutoModelForCausalLM, pipeline
import logging
import torch

# Configure logging
logging.basicConfig(level=logging.DEBUG)

app = Flask(__name__)

# Load the dataset
df = pd.read_csv('data/recs2015_public_v4.csv')

# Load the trained models for each energy type
models = {
    'KWH': joblib.load('models/KWH_model.pkl'),
    'NGXBTU': joblib.load('models/NGXBTU_model.pkl'),
    'FOXBTU': joblib.load('models/FOXBTU_model.pkl'),
    'LPXBTU': joblib.load('models/LPXBTU_model.pkl')
}

# Load the HuggingFace model
model_name = "TinyLlama/TinyLlama-1.1B-Chat-v1.0"
logging.debug("Loading HuggingFace tokenizer and model")
tokenizer = AutoTokenizer.from_pretrained(model_name)
model_hf = AutoModelForCausalLM.from_pretrained(model_name)
pipe = pipeline("text-generation", model=model_hf, tokenizer=tokenizer, torch_dtype=torch.bfloat16, device_map="auto")
logging.debug("HuggingFace tokenizer and model loaded")

def get_house_characteristics(house_id):
    logging.debug(f"Fetching characteristics for house ID: {house_id}")
    house_data = df[df['DOEID'] == house_id]
    if house_data.empty:
        return None
    return house_data.iloc[0].to_dict()

def get_statistical_analysis(house_id, energy_type, house_characteristics):
    logging.debug(f"Performing statistical analysis for house ID: {house_id} and energy type: {energy_type}")
    # Filter similar houses by category
    similar_houses = df[(df['REGIONC'] == house_characteristics['REGIONC']) & 
                        (df['TYPEHUQ'] == house_characteristics['TYPEHUQ'])]

    stats = similar_houses[energy_type].describe()
    return stats

def predict_future_consumption(house_characteristics, energy_type):
    logging.debug(f"Predicting future consumption for energy type: {energy_type}")
    house_df = pd.DataFrame([house_characteristics])
    model = models[energy_type]
    predicted_consumption = model.predict(house_df)[0]
    logging.debug(f"Predicted future consumption: {predicted_consumption}")
    return predicted_consumption

def provide_recommendations(house_id, energy_type):
    logging.debug(f"Providing recommendations for house ID: {house_id} and energy type: {energy_type}")
    house_characteristics = get_house_characteristics(house_id)
    if not house_characteristics:
        logging.error("House ID not found")
        return "House ID not found."

    stats = get_statistical_analysis(house_id, energy_type, house_characteristics)
    if stats is None:
        logging.error("Could not perform statistical analysis")
        return "Could not perform statistical analysis."

    predicted_consumption = predict_future_consumption(house_characteristics, energy_type)

    comparison = ""
    if stats["mean"] != 0:
        comparison = f"This is {((house_characteristics[energy_type] - stats['mean']) / stats['mean'] * 100):.2f}% {'higher' if house_characteristics[energy_type] > stats['mean'] else 'lower'} than the average consumption of similar houses."

    analysis_text = (f"House ID: {house_id}\n"
                     f"Energy Type: {energy_type}\n"
                     f"Current Consumption: {house_characteristics[energy_type]} kWh\n"
                     f"Mean Consumption: {stats['mean']} kWh\n"
                     f"Standard Deviation: {stats['std']} kWh\n"
                     f"25th Percentile: {stats['25%']} kWh\n"
                     f"50th Percentile: {stats['50%']} kWh\n"
                     f"75th Percentile: {stats['75%']} kWh\n"
                     f"Predicted Future Consumption: {predicted_consumption} kWh\n"
                     f"{comparison}\n"
                     f"Provide a detailed and personalized recommendation based on the above analysis for an apartment unit in a smart city.")

    logging.debug("Generating recommendation using HuggingFace model")
    messages = [
        {
            "role": "system",
            "content": "You are an energy consumption expert. You provide detailed and actionable recommendations to help users optimize their energy consumption based on data analysis. Ensure your recommendations are practical, easy to understand, and suitable for residents of apartment units in a smart city."
        },
        {
            "role": "user",
            "content": analysis_text
        }
    ]

    prompt = pipe.tokenizer.apply_chat_template(messages, tokenize=False, add_generation_prompt=True)
    outputs = pipe(prompt, max_new_tokens=256, do_sample=True, temperature=0.7, top_k=50, top_p=0.95)
    recommendation = outputs[0]["generated_text"].split("</s>")[-1].strip()
    logging.debug(f"Generated recommendation: {recommendation}")
    
    return recommendation

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    user_input = request.json
    logging.debug(f"Received input: {user_input}")
    house_id = user_input.get("house_id")
    energy_type = user_input.get("energy_type")
    
    if not house_id or not energy_type:
        logging.error("House ID and Energy Type are required.")
        return jsonify(response="House ID and Energy Type are required.")
    
    recommendation = provide_recommendations(house_id, energy_type)
    
    return jsonify(response=recommendation)

if __name__ == "__main__":
    app.run(port=5000, debug=True)