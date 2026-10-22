def generationenprinzip(input_tag):
    input_tag = int(input_tag)

    if input_tag < 1 or input_tag > 365:
        raise ValueError("Die Tagesnummer muss zwischen 1 und 365 liegen.")

    generation = 1  # Standardmäßig auf Generation 1 setzen
    if input_tag % 28 == 0:
        generation = 3
    elif input_tag % 7 == 0:
        generation = 2
    return generation


generationen = {
    1: "Sohn",
    2: "Vater",
    3: "Großvater"
}

print("Bitte geben Sie die Tagesnummer ein (1-365): ")
input_tag = int(input())
result = generationenprinzip(input_tag)
print(f"Die Tagesnummer {input_tag} gehört zur Generation {generationen[result]}")