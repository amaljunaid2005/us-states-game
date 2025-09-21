import turtle
import pandas
from pandas.core.interchange.dataframe_protocol import DataFrame

screen=turtle.Screen()
screen.title("U.S. States Guessing Game")
image= "blank_states_img.gif"
screen.addshape(image)
turtle.shape(image)

correct_count=0
game=True
states_data=pandas.read_csv("50_states.csv")
states_list=states_data.state.to_list()
guessed_states=[]



while game:
    user_ans= screen.textinput(f"{correct_count}/50 States Correct", "Enter another state").title()
    if user_ans=="Exit":
        missing_states=[state for state in states_list if state not in guessed_states]
        missing_states_df=pandas.DataFrame(missing_states)
        missing_states_df.to_csv("states_to_learn.csv")
        game=False
    if user_ans in states_list:
        guessed_states.append(user_ans)
        correct_count += 1
        x = (states_data[states_data.state == user_ans]).x.item()
        y = (states_data[states_data.state == user_ans]).y.item()
        t = turtle.Turtle()
        t.hideturtle()
        t.penup()
        t.goto(x, y)
        t.write(user_ans)






screen.exitonclick()