class Car:
    def __init__(self, model: str, speed: float) -> None:
        self._model: str = model
        self._speed: float = speed

    def __str__(self) -> str:
        return f'Автомобиль: {self._model}, Скорость: {self._speed}'

    def __add__(self, other: float | int) -> 'Car':
        if isinstance(other, float) or isinstance(other, int):
            return self.__class__(self._model, self._speed + other)
        else:
            raise TypeError('Вы можете складывать только числа типа float с этим объектом')

    def __sub__(self, other: float | int) -> 'Car':
        if isinstance(other, float) or isinstance(other, int):
            new_speed = self._speed - other
            return self.__class__(self._model, new_speed)
        else:
            raise TypeError('Вы можете вычитать только числа типа float с этим объектом')

    def distance(self, time: int | float) -> float | int:
        if isinstance(time, int):
            return self._speed * time
        else:
            raise TypeError('Вы можете указывать время только числами')

    def get_speed(self) -> float | int:
        return self._speed

    def get_model(self) -> str:
        return self._model
