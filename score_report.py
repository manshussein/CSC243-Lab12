def main():
    scores = {}
    count = 0
    try:
        with open("scores.txt", "r") as file:
            for line in file:
                name, score = line.strip().split(",")
                try:
                    score = int(score)
                except ValueError:
                    continue
                scores[name] = score
                count += 1
    except FileNotFoundError:
        print("File not found.")
        return
    print(scores["Karim"])
    print(count)
    scores["Maya"] = 88
    del scores["Nour"]
    with open("scores.txt", "w") as file:
        for name in scores:
            file.write(name + "," + str(scores[name]) + "\n")
    with open("pass.txt", "w") as file:
        for name in scores:
            if scores[name] >= 60:
                file.write(name + "\n")
main()

main()
