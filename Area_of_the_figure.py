class Figure:

    """
    Осуществляет расчет площади геометрических фигур
    """

    def __init__(self, figure_type=None, data=None):

        self.type = figure_type.lower()
        self.data = data
        self.area = float()

    def calculate_area(self):

        if self.type in ['triangle', 'треугольник']:
            a, b, c = sorted([float(x) for x in self.data.split(':')])
            # где c самая длинная сторона треугольника.
            if a**2 + b**2 == c**2:  # проверка является ли треугольник прямоугольным
                self.area = a * b / 2
            else:
                p = (a + b + c) / 2
                self.area = (p * (p - a) * (p - b) * (p - c)) ** 0.5

        elif self.type in ['circle', 'круг']:
            r = float(self.data)
            self.area = 3.14159 * r ** 2

        else:
            raise TypeError('Неверно указан тип фигуры')

        return self.area
