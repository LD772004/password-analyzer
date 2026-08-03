import re
import random
import string


def password_strength(password: str) -> dict:
    score = 0
    feedback = []

    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
    else:
        feedback.append("trop court")

    if re.search(r"[A-Z]", password) and re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("manque de majuscules ou de minuscules")

    if re.search(r"\d", password):
        score += 1
    else:
        feedback.append("ajouter des chiffres")

    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        feedback.append("ajouter des caractères spéciaux")

    common_patterns = ["1234", "password", "qwerty", "abc123", "admin"]
    if any(pattern in password.lower() for pattern in common_patterns):
        feedback.append("mot de passe trop commun")

    return {"score": score, "feedback": feedback}


def generate_strong_password(length=12) -> str:
    chars = string.ascii_letters + string.digits + string.punctuation
    return "".join(random.choice(chars) for _ in range(length))


if __name__ == "__main__":
    pwd = input("entrez un mot de passe à analyser: ")
    result = password_strength(pwd)
    print(f"\nScore de sécurité : {result['score']}/5")
    if result["feedback"]:
        print("Conseils :")
        for f in result["feedback"]:
            print("-", f)
    input("\nAppuyez sur Entrée pour générer un mot de passe fort...")
    if input:
        print("\nExemple de mot de passe fort :", generate_strong_password())
