from flask import Flask, request, jsonify  
from flask_cors import CORS 

app = Flask(__name__)  
CORS(app) 


@app.route('/hesapla-getiri', methods=['POST'])
def hesapla_getiri():                          
    data = request.get_json()                  
    ana_para = data.get('anaPara')             
    getiri_orani = data.get('getiriOrani')

    if ana_para is None or getiri_orani is None:    
        return jsonify({'error': 'Eksik veri gönderildi.'}), 500

    getiri = ana_para * (getiri_orani / 100)    
    return jsonify({'getiri': getiri})          

if __name__ == '__main__':                    
    app.run(debug=False)                       



