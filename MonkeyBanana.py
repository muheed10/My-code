class MonkeyBananaProblem:
    def __init__(self, shelf_height, ladder_position, ladder_height):
        self.shelf_height = shelf_height
        self.ladder_position = ladder_position
        self.ladder_height = ladder_height
        self.monkey_position = 0

    def move_ladder(self):
        if self.ladder_position != self.shelf_height:
            print("Move the ladder to the shelf.")
            self.ladder_position = self.shelf_height
        else:
            print("The ladder is already at the correct position.")

    def climb_ladder(self):
        if self.ladder_position == self.shelf_height:
            print("The monkey climbs the ladder.")
            self.monkey_position = self.shelf_height
        else:
            print("The monkey cannot climb, the ladder is not at the correct position.")

    def grab_bananas(self):
        if self.monkey_position == self.shelf_height:
            print("The monkey grabs the bananas!")
        else:
            print("The monkey cannot grab the bananas, it's not on the shelf yet.")

    def solve(self):
        print("Step 1: Move the ladder to the shelf.")
        self.move_ladder()
        print("Step 2: The monkey climbs the ladder.")
        self.climb_ladder()
        print("Step 3: The monkey grabs the bananas.")
        self.grab_bananas()


if __name__ == "__main__":
    shelf_height = 3
    ladder_position = 0
    ladder_height = 3

    problem = MonkeyBananaProblem(shelf_height, ladder_position, ladder_height)
    problem.solve()
