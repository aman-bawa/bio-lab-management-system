from functools import reduce

from database import researchers, samples
from models import Researcher, Sample
from report import generate_report
from utils import sample_generator,introduce_all


def create_obj_researcher():
    data_researcher = []
    invalid_researchers = []
    for values in researchers:
        try:
            obj = Researcher(*values)
            data_researcher.append(obj)
        except ValueError as err:
            invalid_researchers.append(values)
            print(err)
    return data_researcher


def create_sample_obj():
    data_sample = []
    invalid_samples = []
    for value in samples:
        try:
            obj = Sample(*value)
            data_sample.append(obj)
        except ValueError as err:
            invalid_samples.append(value)
            print(err)

    return data_sample


@introduce_all
def introduction(all_obj):
    for obj in all_obj:
        obj.introduce()

def use_gen(data_sample):
    element = sample_generator(data_sample)
    print(next(element))
    print(next(element))
    for i in element:
        print(i)

def analysis(data_sample,data_researcher):
    salary_increase = list(map(lambda x: (x.name, x.salary * 1.15), data_researcher))
    print("salary increased by 15 percent", salary_increase)
    high_gc = list(filter(lambda x: x.gc_content > 70, data_sample))
    high_gc_list = []
    for i in high_gc:
        high_gc_list.append(i.sample_id)
    total_salary= reduce(lambda acc, item: acc + item.salary, data_researcher, 0)
    print(total_salary)
    researcher_name = []
    sample_name = []
    for researcher in data_researcher:
        researcher_name.append(researcher.name)
    for sample in data_sample:
        sample_name.append(sample.sample_id)
    research_sample= list(zip(researcher_name,sample_name))
    print(research_sample)
    return high_gc_list,researcher_name,total_salary


def data_comprehensions(data_sample,data_researcher):
    high_dna_length = [char.sample_id for char in data_sample if char.dna_length > 50000]
    print("samples which have dna length more than 50000", high_dna_length)
    dict_id_gc = {k.sample_id: k.gc_content for k in data_sample}
    print(dict_id_gc)
    unique_field = {char.field for char in data_researcher}
    print(unique_field)
    return unique_field

def enumeration(researcher_name):
    for i, char in enumerate(researcher_name):
        print(i, char)
def sorting(data_sample):
    data_sample.sort(key=lambda x: x.gc_content, reverse=True)
    for i in data_sample:
        print(i.sample_id, i.gc_content)

def statistics_for_report(data_sample,data_researcher):
    total_researchers = len(data_researcher)
    total_samples = len(data_sample)
    sum_gc_content= 0
    high_gc_sample = data_sample[0]
    low_gc_sample = data_sample[0]
    high_gc_value = data_sample[0].gc_content
    low_gc_value = data_sample[0].gc_content
    for i in data_sample:
        sum_gc_content += i.gc_content
        if i.gc_content > high_gc_value:
            high_gc_value = i.gc_content
            high_gc_sample = i
        if i.gc_content < low_gc_value:
            low_gc_value = i.gc_content
            low_gc_sample = i
    highest_gc_sample = high_gc_sample.sample_id
    lowest_gc_sample = low_gc_sample.sample_id
    average_gc = sum_gc_content / total_samples
    return total_researchers,total_samples,high_gc_value,highest_gc_sample,lowest_gc_sample,average_gc

def main():
    data_researcher=create_obj_researcher()
    data_sample=create_sample_obj()
    all_obj = data_researcher + data_sample
    introduction(all_obj)
    high_gc_list,researcher_name, total_salary=analysis(data_sample,data_researcher)
    unique_field=data_comprehensions(data_sample,data_researcher)
    enumeration(researcher_name)
    use_gen(data_sample)
    sorting(data_sample)
    total_researchers,total_samples,high_gc_maximum,highest_gc_sample,lowest_gc_sample,average_gc=statistics_for_report(data_sample,data_researcher)
    generate_report(total_researchers,total_samples,highest_gc_sample,lowest_gc_sample,average_gc,total_salary,high_gc_list,unique_field)

if __name__ == "__main__":
    main()





