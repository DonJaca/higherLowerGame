import game_data
import random
import art
base = game_data.data
logo = art.logo
vs = art.vs
game_over = False
def show_pick(pick):
    return f"{pick['name']} a {pick['description']} from {pick['country']}"
def check_followers(pick_one, pick_second, user_input):

    if pick_one['follower_count'] > pick_second['follower_count']:
        return user_input == "a"
    else:
        return user_input == "b"
score = 0
print(logo)
second_pick = random.choice(base)

while game_over == False:
    first_pick = second_pick
    second_pick = random.choice(base)
    print(show_pick(first_pick))
    print(vs)
    print(show_pick(second_pick))
    user_decision = input("Who have more followers? Type  'a' or 'b' ?")
    is_correct = check_followers(first_pick, second_pick, user_decision)
    if is_correct:
        score += 1
        print("\n"* 20)
        print(f"Correct! , plus 1 point. You have {score} points.")


    else:
        print(f"Wrong, game over. You got {score} points. ")
        game_over = True


