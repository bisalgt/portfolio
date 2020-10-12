from django.db import models


class PhoneNumber:
    def __init__(self, number):
        self.number = number

    def display_phone(self):
        print(f'The phone number is { self.number}')

class PhoneNumberField(models.Field):
    description = 'phone number of only ten digits!'
    def __init__(self, *args, **kwargs):
        print('args', *args)
        # kwargs['max_length'] = max_length
        kwargs['unique'] = True
        print('kwargs', kwargs)
        super().__init__(*args, **kwargs)
    
    # def deconstruct(self):
    #     name, path, args, kwargs = super().deconstruct()
    #     del kwargs['max_length']
    #     del kwargs['unique']
    #     return name, path, args, kwargs

    def db_type(self, connection):
        return f'integer'

class Phone(models.Model):
    phone_number = PhoneNumberField(max_length=10)

    def __str__(self):
        return f'{self.phone_number}'

