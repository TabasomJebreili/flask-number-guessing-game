from flask import Flask
import random


app = Flask(__name__)
random_number = random.randint(0, 9)


@app.route("/")
def home():
    return ("<h1>Guess a number between 0 and 9</h1><img src='https://media.giphy.com/media/3o7aCSPqXE5C6T8tBC"
            "/giphy.gif'>")


@app.route("/<guessed_number>")
def result(guessed_number):
    if int(guessed_number) < random_number:
        return ("<h1 style='color: red;'>Too low, try again!</h1><img src='https://media4.giphy.com/media/v1.Y2lkPTc"
                "5MGI3NjExdnNoN2RsOW8xeDFqZjVlb2g5aG5xd2Jsa3I2ZXdtdDZqc3NnM3ducSZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9"
                "Zw/jPAdK8Nfzzwt2/giphy.gif'>")
    elif int(guessed_number) > random_number:
        return ("<h1 style='color: blue;'>Too high, try again!</h1><img src='https://media.giphy.com/media/9HIkOJGJVU"
                "vDXZ8Kpy/giphy.gif?cid=ecf05e47lqxw5rzf158wchazy3a7auvzsqhs74t5dxx0fh0w&ep=v1_gifs_search&rid="
                "giphy.gif&ct=g'>")
    else:
        return ("<h1 style='color: green;'>You found me!</h1><img src='https://media4.giphy.com/media/v1.Y2lkP"
                "Tc5MGI3NjExOWVqb3QyMzNsdDF"
                "vcjducDV4a3A3ZzRhcGx4ZzZ4emxpOHR0Zjh1YiZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/kyLYXonQ"
                "YYfwYDIeZl/giphy.gif'>")


if __name__ == "__main__":
    app.run(debug=True)