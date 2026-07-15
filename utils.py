def introduce_all(func):
    def wrapper(*args, **kwargs):
        print("==========================START==========================")
        func(*args, **kwargs)
        print("============================END==========================")

    return wrapper



def sample_generator(data_sample):
    for i in data_sample:
        yield i.sample_id
