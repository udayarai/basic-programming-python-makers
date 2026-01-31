# class Person():
#     def __init__(self, name, birthday, favourite_language):
#         self.name = name
#         self.birthday = birthday
#         self.favourite_language = favourite_language
# person1 = Person("Alan Turning", "June 23, 1912", "Standard Description")

# print(person1.name, person1.birthday, person1.favourite_language)


class Person():
    def __init__(self, first_name, surname):
# note that we're not using instance variables here
        self.first_name = first_name
        self.surname = surname

    def full_name(self):
        # will this work without using instance variables above?
        return f"{self.first_name} {self.surname}"

alan_turing= Person("Alan", "Turing")
alan_turing.full_name()
# what gets returned here?






class Animal():
    def __init__(self, name, type, legs):
        self.name = name
        self.type = type
        self.legs = legs

animal1 = Animal("cat", "mammal", 4)
print(f"{animal1.name} is a {animal1.type} and it has {animal1.legs} legs")


class Plant():
    def __init__(self, name, sci_name, fruit):
        self.name = name
        self.sci_name = sci_name
        self.fruit = fruit

    def fact(self):
        return f"{plant1.name} scientific name is {plant1.sci_name} and produces {plant1.fruit}"

plant1 = Plant("Mustard", "Brassica Campestris", "mustard seed")
print(plant1.fact())
