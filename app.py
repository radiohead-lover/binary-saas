from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

usage_counter = 0

@app.route('/convert', methods=['POST'])
def convert_logic():
    global usage_counter
    data = request.json
    
    input_value = data.get('inputValue').strip()
    from_base = int(data.get('fromBase'))  # Can be 2, 8, 10, or 16

    if not input_value:
        return jsonify({"status": "error", "message": "Input cannot be empty!"})

    try:
        # Step 1: Universally convert ANY input base into a Python standard base-10 integer
        decimal_num = int(input_value, from_base)
        
        # Step 2: Convert that integer into all 4 formats
        bin_str = bin(decimal_num)[2:]
        oct_str = oct(decimal_num)[2:]
        dec_str = str(decimal_num)
        hex_str = hex(decimal_num)[2:].upper()
        
        usage_counter += 1
        
        # Step 3: Return all formats to the frontend layout
        return jsonify({
            "status": "success",
            "binary": bin_str,
            "octal": oct_str,
            "decimal": dec_str,
            "hexadecimal": hex_str,
            "currentUsage": usage_counter
        })
        
    except ValueError:
        base_names = {2: "Binary (0-1)", 8: "Octal (0-7)", 10: "Decimal (0-9)", 16: "Hexadecimal (0-9, A-F)"}
        return jsonify({
            "status": "error",
            "message": f"Invalid format! For base {from_base}, use characters allowed in {base_names[from_base]}."
        })

if __name__ == '__main__':
    app.run(port=5000, debug=True)