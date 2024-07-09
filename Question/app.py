from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

def read_questions_from_file(filename):
    questions = []
    with open(filename, 'r', encoding='utf-8') as file:
        lines = file.readlines()
        i = 0
        while i < len(lines):
            if lines[i].startswith('Question:'):
                question = {}
                question['question'] = lines[i].strip().split('Question: ')[1].strip()
                i += 1
                options = []
                while i < len(lines) and lines[i].startswith('Options:'):
                    options.extend(lines[i].strip().split('Options: ')[1].strip().split(' | '))
                    i += 1
                question['options'] = options
                if i < len(lines) and lines[i].startswith('Answer:'):
                    question['answer'] = lines[i].strip().split('Answer: ')[1].strip()
                questions.append(question)
            i += 1
    return questions

questions_file = 'python_mcq_questions.txt'
quiz_questions = read_questions_from_file(questions_file)

@app.route('/api/questions', methods=['GET'])
def get_questions():
    return jsonify({'questions': quiz_questions})

@app.route('/api/submit', methods=['POST'])
def submit_quiz():
    score = 0
    answers = request.json.get('answers')

    for index, question in enumerate(quiz_questions):
        correct_answer = question['answer']
        if answers[index] == correct_answer:
            score += 1

    return jsonify({'score': score})

if __name__ == '__main__':
    app.run(debug=True)
