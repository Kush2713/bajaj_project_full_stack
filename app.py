from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/bfhl', methods=['POST'])
def bfhl():
    try:
        data = request.get_json().get('data')
        if not data:
            return jsonify({"is_success": False, "message": "No data provided"}), 400

        even_numbers = []
        odd_numbers = []
        alphabets = []
        special_characters = []
        total_sum = 0
        concat_alpha = ""

        for item in data:
            if item.isdigit():
                num = int(item)
                if num % 2 == 0:
                    even_numbers.append(item)
                else:
                    odd_numbers.append(item)
                total_sum += num
            elif item.isalpha():
                alphabets.append(item.upper())
                concat_alpha += item
            else:
                special_characters.append(item)

        # reverse + alternate caps (starting with uppercase)
        concat_string = ""
        rev = concat_alpha[::-1]
        for i, c in enumerate(rev):
            concat_string += c.upper() if i % 2 == 0 else c.lower()

        response = {
            "is_success": True,
            "user_id": "kushagra_sharma_27012003",
            "email": "kushagrasharma27012003@gmail.com",
            "roll_number": "22BCE8467",
            "odd_numbers": odd_numbers,
            "even_numbers": even_numbers,
            "alphabets": alphabets,
            "special_characters": special_characters,
            "sum": str(total_sum),
            "concat_string": concat_string
        }

        return jsonify(response), 200

    except Exception as e:
        return jsonify({"is_success": False, "error": str(e)}), 500

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=8000)
