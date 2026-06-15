from flask import Flask, redirect, url_for, session, request, render_template
import sqlite3
from random import *
from db_scripts import get_que, get_quiz, check_answer
import os
def index():
    if request.method == 'GET':
        start_quiz(-1)
        return quizto_form()
    elif request.method == 'POST':
        g = request.form.get('quiz')
        start_quiz(g)
        return redirect(url_for('test'))

def save_answers():
    answer = request.form.get('ans_text')
    quest_id = request.form.get('q_id')
    session['last_que'] = quest_id
    session['total'] += 1
    if check_answer(quest_id, answer):
        session['answers'] += 1

def test():
    if not ('select_quiz' in session) or int(session['select_quiz']) < 0:
        return redirect(url_for('index'))
    else:
        if request.method == 'POST':
            save_answers()
        next_question = get_que(session['last_que'], session['select_quiz'])
        if next_question is None or len(next_question) == 0:
            return redirect(url_for('result'))
        else:
            return question_form(next_question)

def result():
    v = render_template('result.html', num_right = session['answers'], num_all = session['total'])
    session.clear()
    return v

def start_quiz(quiz_id):
    session['select_quiz'] = quiz_id
    session['last_que'] = 0
    session['answers'] = 0
    session['total'] = 0

def quizto_form():
    n = get_quiz()
    return render_template('start.html', n = n)

def question_form( question):
    answer_list = [question[2], question[3], question[4], question[5]]
    shuffle(answer_list)
    return render_template('test.html', question = question[1], quest_id = question[0], answer_list = answer_list)
    
folder = os.getcwd()
app = Flask(__name__, template_folder=folder, static_folder=folder)   

app.add_url_rule('/', 'index', index, methods = ['get', 'post']) 
app.add_url_rule('/index', 'index', index, methods = ['get', 'post'])   
app.add_url_rule('/test', 'test', test, methods = ['get', 'post'])
app.add_url_rule('/result', 'result', result)
app.config['SECRET_KEY'] = '1'
if __name__ == "__main__":
    app.run(host=("0.0.0.0"))
