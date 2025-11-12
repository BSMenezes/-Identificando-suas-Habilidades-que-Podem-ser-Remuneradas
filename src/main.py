from model import analyze_skills

def main():
    print("Bem-vindo ao Identificador de Habilidades Remuneradas!")
    skills = input("Liste suas habilidades separadas por vírgula: ")
    suggestions = analyze_skills(skills)
    print("
Habilidades com potencial de remuneração:")
    for s in suggestions:
        print(f"- {s}")

if __name__ == "__main__":
    main()
