import json

questions = {
    "quiz": [
        {"q": "2+2?", "a": "4"},
        {"q": "capital of pakistan?", "a": "islamabad"}
    ]
}


with open("quiz.json", "w") as f:
    json.dump(questions, f)


with open("quiz.json", "r") as f:
    data = json.load(f)

    score = 0  

    for item in data["quiz"]:
        ans = input(item["q"] + " ")

        if ans.lower() == item["a"].lower():
            score += 1
            print("Correct!")
        else:
            print("Wrong! You failed.")
            break   
