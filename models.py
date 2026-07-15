from biolab.utils import introduce_all


class Researcher:
    def __init__(self, name, age, field, salary):
        self.name = name
        if age < 18:
            raise ValueError(f"{self.name}: Age is less than 18 ")
        self.age = age
        self.field = field
        if salary < 0:
            raise ValueError(f"{self.name}: Salary is less than 0")
        self.salary = salary

    @introduce_all
    def introduce(self):
        print(
            f"my name is {self.name} and my age is {self.age} and my field is {self.field} and my salary is {self.salary}"
        )

    def increase_salary(self, percent):
        self.salary += self.salary * (percent * 0.01)
        return self.salary


class Sample:
    def __init__(self, sample_id, organism, dna_length, gc_content):
        self.sample_id = sample_id
        self.organism = organism
        if dna_length <= 0:
            raise ValueError(f"{self.sample_id}: DNA length is less than 0")

        self.dna_length = dna_length
        if gc_content < 0 or gc_content > 100:
            raise ValueError(f"{self.sample_id}: GC content is not between 0 and 100")
        self.gc_content = gc_content

    @introduce_all
    def introduce(self):
        print(
            f"my sample is {self.sample_id} and  organism is {self.organism} and it has dna length {self.dna_length} and gc content {self.gc_content}"
        )

    def is_high_gc(self):
        return self.gc_content > 70
