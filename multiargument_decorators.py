def add_all(*args):
    print(args)

add_all(1, 3, 5, 7)


def pretty_print(**kwargs):
    for k, v in kwargs.items():
        print(f'For {k} we have {v}')

pretty_print(username = 'Jose123', access_level='admin')

