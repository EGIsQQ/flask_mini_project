from flask import Flask, request, render_template
from utils import load_candidates_from_json, get_candidate, get_candidates_by_name, get_candidates_by_skill, get_position, get_img, get_skills
import json

app = Flask(__name__)

with open('project2/candidates.json', 'r', encoding='utf-8') as file:
    data = json.load(file)

@app.route('/')
def main_page():
    items = load_candidates_from_json(data)
    return render_template('list.html', items=items)

@app.route('/candidate/<x>')
def candidate_page(x):
    name = get_candidate(x, data)
    position = get_position(x, data)
    img = get_img(x, data)
    skills = get_skills(x, data)
    return render_template('single.html', name=name, position=position, img=img, skills=skills)

@app.route('/search/<candidate_name>')
def search_candidate(candidate_name):
    items = load_candidates_from_json(data)
    found_candidates = []
    for item in items:
        if candidate_name == item.split()[0]:
            found_candidates.append(item)
    return render_template('search.html', found_candidates=found_candidates)

@app.route('/skill/<skill_name>')
def search_candidate_for_skill(skill_name):
    candidates = get_candidates_by_skill('python', data)
    return render_template('skill.html', skill_name=skill_name, candidates=candidates)

app.run(debug=True)