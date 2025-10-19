
from flask import Flask, request, jsonify 
from llm_inference import response_generation

app = Flask (__name__)

@app.route('/inference',methods = ['POST'])
def inference():

    data = request.get_json()

    if not data or 'text' not in data :
        return jsonify({'error': 'Missing text in json body'}), 400 
    
    input_prompt = data['text']
    model = data.get('model','phi3')

    result = response_generation(input_prompt, model)
    
    return jsonify({'result' : result})

if __name__ == '__main__':
    app.run(debug=True)