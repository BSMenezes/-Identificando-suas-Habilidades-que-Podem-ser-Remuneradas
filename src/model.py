def analyze_skills(skills):
    skill_list = [s.strip().lower() for s in skills.split(',')]
    monetizable = []
    for skill in skill_list:
        if skill in ["programação", "design", "marketing", "edição de vídeo", "tradução", "consultoria"]:
            monetizable.append(f"{skill.capitalize()} - Alta demanda no mercado")
        else:
            monetizable.append(f"{skill.capitalize()} - Pesquise oportunidades em plataformas freelancers")
    return monetizable
