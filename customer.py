class Customer:
    # 各問のコードが期待通り動作するように実装
    def __init__(self, first_name, family_name, age):
        self.first_name = first_name
        self.family_name = family_name
        self.age = age

    def full_name(self):
        return self.first_name + " " + self.family_name

    def age(self):
        return self.age

    def entry_fee(self):
        if self.age <= 3:
            return 0

        if self.age < 20:
            return 1000

        if self.age >= 75:
            return 500

        if self.age >= 65:
            return 1200

        return 1500

    def info_csv(self):
        return self.full_name() + "," + str(self.age) + "," + str(self.entry_fee())

    def info(self, sep=""):
        return self.full_name() + sep + str(self.age) + sep + str(self.entry_fee())
