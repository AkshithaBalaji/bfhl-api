from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/bfhl', methods=['POST'])
def bfhl():
    try:
        data = request.get_json().get("data", [])

        odd_numbers = []
        even_numbers = []
        alphabets = []
        special_characters = []
        total_sum = 0

        for item in data:
            if item.isdigit():
                num = int(item)
                total_sum += num
                if num % 2 == 0:
                    even_numbers.append(item)
                else:
                    odd_numbers.append(item)
            elif item.isalpha():
                alphabets.append(item.upper())
            else:
                special_characters.append(item)

        concat_string = ''.join(alphabets)[::-1]
        concat_string = ''.join(
            ch.upper() if i % 2 == 0 else ch.lower()
            for i, ch in enumerate(concat_string)
        )

        response = {
            "is_success": True,
            "user_id": "Akshitha_20012005",
            "email": "akshitha.2022@vitstudent.ac.in",
            "roll_number": "22BLC1143",
            "odd_numbers": odd_numbers,
            "even_numbers": even_numbers,
            "alphabets": alphabets,
            "special_characters": special_characters,
            "sum": str(total_sum),
            "concat_string": concat_string
        }

        return jsonify(response), 200

    except Exception as e:
        return jsonify({"is_success": False, "error": str(e)}), 400

if __name__ == '__main__':
    app.run(port=5000, debug=True)
