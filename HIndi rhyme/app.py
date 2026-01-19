import requests
from flask import Flask, request, jsonify

app = Flask(__name__)

# 1. Fetch the word list once when the server starts
WORD_LIST_URL = "https://raw.githubusercontent.com/hindiresources/wordlist/master/hindi_words.txt"
all_words = requests.get(WORD_LIST_URL).text.splitlines()

def count_matras(word):
    """A simple function to calculate Matra weight of a Hindi word."""
    guru_chars = ['ा', 'ी', 'ू', 'े', 'ै', 'ो', 'ौ', 'ं', 'ः']
    count = 0
    for char in word:
        if char in guru_chars:
            count += 2
        else:
            count += 1
    return count

@app.route('/find_rhymes', methods=['GET'])
def find_rhymes():
    user_word = request.args.get('word')
    if not user_word:
        return jsonify({"error": "No word provided"})

    # 2. Extract Suffix (Tuk) - last 2 characters
    suffix = user_word[-2:]
    target_matra = count_matras(user_word)

    # 3. Filter words that rhyme AND have the same matra count
    # This ensures the 'sanctity' of the meter
    matches = [
        w for w in all_words 
        if w.endswith(suffix) and count_matras(w) == target_matra and w != user_word
    ]

    return jsonify({
        "original_word": user_word,
        "matra_count": target_matra,
        "rhymes": matches[:15] # Return top 15 results
    })

if __name__ == '__main__':
    app.run(debug=True)
    
