ABILITIES = ["pass", "hold", "shoot", "dribble"]


class ability:
    def __init__(self):
        pass

    def show(self):
        print(f"The Abilities of player are: \n")
        for i in range(len(ABILITIES)):
            print(f"\n{i+1}. {ABILITIES[i]}")


class Test:
    def __init__(self):
        pass

    def abilities(self):
        try:
            obj=ability()
            print("\033[92mSuccessful!\033[0m")
        except Exception as e:
            print("\033[91mError! \033[0m", e)



