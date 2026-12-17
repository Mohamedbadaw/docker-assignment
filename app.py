NAME = "Mohamed El-Saeed Mohamed Hassan Badawy"
STUDENT_ID = "220250054"
DOCKER_HUB = "mbadawy16"

# id, name, price, ram, storage, weight, type
CATALOG = [
    (1, "Laptop A", 500, 8, 256, 1.5, "Office"),
    (2, "Laptop B", 800, 16, 512, 2.0, "Gaming"),
    (3, "Laptop C", 1200, 32, 1024, 2.5, "Gaming"),
    (4, "Laptop D", 650, 16, 512, 1.3, "Office"),
    (5, "Laptop E", 400, 8, 128, 1.8, "Student"),
    (6, "Laptop F", 950, 16, 1024, 1.4, "Office"),
]

# weights: price, ram, storage, weight, type
WEIGHTS = (0.30, 0.25, 0.15, 0.10, 0.20)


def numeric_similarity(wanted, value, column):
    values = [laptop[column] for laptop in CATALOG]
    value_range = max(values) - min(values)
    return max(0.0, 1 - abs(wanted - value) / value_range)


def total_similarity(laptop, requirements):
    budget, ram, storage, weight, kind = requirements
    scores = (
        numeric_similarity(budget, laptop[2], 2),
        numeric_similarity(ram, laptop[3], 3),
        numeric_similarity(storage, laptop[4], 4),
        numeric_similarity(weight, laptop[5], 5),
        1.0 if laptop[6].lower() == kind.lower() else 0.0,
    )
    return sum(w * s for w, s in zip(WEIGHTS, scores))


def main():
    print(f"Name: {NAME}")
    print(f"ID: {STUDENT_ID}")
    print(f"Docker Hub: {DOCKER_HUB}")

    requirements = (
        float(input("Budget (USD): ")),
        float(input("RAM (GB): ")),
        float(input("Storage (GB): ")),
        float(input("Max weight (kg): ")),
        input("Type (Gaming/Office/Student): ").strip(),
    )

    ranked = sorted(
        CATALOG,
        key=lambda laptop: total_similarity(laptop, requirements),
        reverse=True,
    )

    print("\nTop 3 recommendations:")
    for position, laptop in enumerate(ranked[:3], start=1):
        score = total_similarity(laptop, requirements)
        print(f"{position}. {laptop[1]} - similarity {score:.2f}")


if __name__ == "__main__":
    main()
