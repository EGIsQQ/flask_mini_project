import json

def get_skills(id: str, data: list[dict]):
    candidate = data[int(id) - 1]
    skills = candidate.get('skills')
    return skills

def get_img(id: str, data: list[dict]):
    candidate = data[int(id) - 1]
    img = candidate.get('picture')
    return img

def get_position(id: str, data: list[dict]):
    candidate = data[int(id) - 1]
    position = candidate.get("position")
    return position

def load_candidates_from_json(data: list[dict]):
    candidates = []
    for item in data:
        candidates.append(item.get('name'))
    return candidates

def get_candidate(candidate_id: str, data: list[dict]):
    if int(candidate_id) > len(data):
        return f'404'
    return data[int(candidate_id) - 1].get('name')

def get_candidates_by_name(candidate_name: str, data: list[dict]):
    for item in data:
        if item.get('name') == candidate_name:
            return item.get('name')
    return f'Кандидат не найден'

def get_candidates_by_skill(skill_name: str, data: list[dict]):
    candidates = []
    for item in data: 
        skills = item.get('skills').lower().split(',')
        if skill_name.lower() in skills: 
            candidates.append(item.get('name'))
    return candidates


            

