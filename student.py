import numpy as np


class Student:
    def __init__(self, student_id, strategy):
        self.id = student_id
        self.strategy = strategy

        # Main State Variables
        self.ipk = np.random.uniform(2.8, 3.2)
        self.stress = np.random.randint(20, 40)
        self.energy = np.random.randint(70, 90)

        # Achievement Variables
        self.organization_points = 0
        self.competition_points = 0
        self.achievement_count = 0

        # Traits based on strategy
        if strategy == "Akademis":
            self.discipline = np.random.randint(75, 95)
            self.social = np.random.randint(30, 50)
            self.ambition = np.random.randint(50, 70)

        elif strategy == "Organisasi":
            self.discipline = np.random.randint(50, 70)
            self.social = np.random.randint(75, 95)
            self.ambition = np.random.randint(50, 70)

        elif strategy == "Kompetitif":
            self.discipline = np.random.randint(65, 85)
            self.social = np.random.randint(40, 60)
            self.ambition = np.random.randint(80, 100)

        else:  # Seimbang
            self.discipline = np.random.randint(55, 75)
            self.social = np.random.randint(55, 75)
            self.ambition = np.random.randint(55, 75)

        self.grit = np.random.randint(60, 90)

        # History for visualization
        self.history = []

    # ==================================================
    # WEEKLY UPDATE
    # ==================================================
    def update_weekly(self):
        self.energy -= 5
        self.stress -= 2

        self.energy = np.clip(self.energy, 0, 100)
        self.stress = np.clip(self.stress, 0, 100)

    # ==================================================
    # EVENTS
    # ==================================================
    def assignment_event(self, amount=1):
        self.stress += 4 * amount
        self.energy -= 3 * amount

    def quiz_event(self):
        self.stress += 8

    def hangout_event(self):
        acceptance_probability = self.social / 100

        if np.random.random() < acceptance_probability:
            self.stress -= 10
            self.energy -= 8

    def organization_event(self):
        participation_probability = self.social / 100

        if np.random.random() < participation_probability:
            self.organization_points += 1

            self.energy -= 8
            self.stress -= 2

    def competition_event(self):
        participation_probability = self.ambition / 100

        if np.random.random() < participation_probability:

            self.competition_points += 1

            self.energy -= 12
            self.stress += 5

            win_probability = (
                0.5 * self.ambition +
                0.3 * self.discipline +
                0.2 * self.grit
            ) / 100

            if np.random.random() < win_probability:
                self.achievement_count += 1
                self.stress -= 5

    def sick_event(self):
        self.energy -= 25
        self.stress += 15

    # ==================================================
    # STRATEGY EFFECTS
    # ==================================================
    def apply_strategy_behavior(self):

        if self.strategy == "Akademis":
            self.energy -= 4
            self.stress += 3

        elif self.strategy == "Organisasi":
            self.stress -= 2

        elif self.strategy == "Kompetitif":
            self.energy -= 3
            self.stress += 2

        elif self.strategy == "Seimbang":
            pass

    # ==================================================
    # PERFORMANCE MODEL
    # ==================================================
    def calculate_performance(self):

        performance = (
            0.4 * self.discipline +
            0.3 * self.energy -
            0.3 * self.stress
        )

        if self.is_burnout():
            performance *= 0.8

        return performance

    # ==================================================
    # GPA UPDATE
    # ==================================================
    def update_ipk(self):

        performance = self.calculate_performance()

        normalized_performance = performance / 100

        delta = (normalized_performance - 0.3) * 0.05

        self.ipk += delta

        self.ipk = np.clip(self.ipk, 0.0, 4.0)

    # ==================================================
    # BURNOUT
    # ==================================================
    def is_burnout(self):

        if self.stress > 85:
            self.energy -= 10
            self.energy = max(0, self.energy)
            return True

        return False

    # ==================================================
    # ADAPTATION
    # ==================================================
    def adapt_strategy(self, mentor_strategy):
        self.strategy = mentor_strategy

    # ==================================================
    # HISTORY
    # ==================================================
    def save_history(self, week):

        self.history.append({
            "week": week,
            "ipk": self.ipk,
            "stress": self.stress,
            "energy": self.energy,
            "strategy": self.strategy,
            "organization_points": self.organization_points,
            "competition_points": self.competition_points,
            "achievements": self.achievement_count
        })

    # ==================================================
    # REPRESENTATION
    # ==================================================
    def __repr__(self):
        return (
            f"Student("
            f"id={self.id}, "
            f"strategy={self.strategy}, "
            f"ipk={self.ipk:.2f}, "
            f"stress={self.stress:.0f}, "
            f"energy={self.energy:.0f})"
        )