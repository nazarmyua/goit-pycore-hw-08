from .field import Field


class Phone(Field):
    @property
    def value(self):
        return super().value

    @Field.value.setter
    def value(self, value):
        if not (len(value) == 10 and value.isdigit()):
            raise ValueError(f"invalid value {value}")
        self._value = value

    def __str__(self):
        return f"{self.value}"
