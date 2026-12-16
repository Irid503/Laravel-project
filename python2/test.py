import subprocess
import sys
import pytest

from fact import fact_it, fact_rec
from show_employee import show_employee
from sum_and_sub import sum_and_sub
from process_list import process_list, process_list_gen, process_list_old
from my_sum import my_sum
from files_sort import sort_files
from file_search import find_file, first_lines
from email_validation import fun, filter_mail
from fibonacci import fibonacci, cube
from average_scores import compute_average_scores
from plane_angle import Point, plane_angle
from phone_number import sort_phone
from people_sort import name_format
from complex_numbers import Complex
from circle_square_mk import circle_square_mk
from log_decorator import function_logger
import math


def run_argv(filename, args):
    """Запускает программу с аргументами командной строки (для my_sum_argv.py)."""
    proc = subprocess.run([sys.executable, filename] + args,
                          capture_output=True, text=True, check=False)
    return proc.stdout.strip()


# ---------- 1. Факториал ----------
fact_data = [(1, 1), (2, 2), (5, 120), (10, 3628800), (20, 2432902008176640000)]

@pytest.mark.parametrize("n, expected", fact_data)
def test_fact_it(n, expected):
    assert fact_it(n) == expected

@pytest.mark.parametrize("n, expected", fact_data)
def test_fact_rec(n, expected):
    assert fact_rec(n) == expected

def test_fact_rec_equals_fact_it_big():
    # большое n: глубокая рекурсия не должна падать
    assert fact_rec(900) == fact_it(900)


# ---------- 2. Данные сотрудника ----------
def test_show_employee_with_salary():
    assert show_employee("Иванов Иван Иванович", 30000) == "Иванов Иван Иванович: 30000 ₽"

def test_show_employee_default_salary():
    assert show_employee("Петров Пётр") == "Петров Пётр: 100000 ₽"

def test_show_employee_keyword_args():
    assert show_employee(salary=500, name="Анна") == "Анна: 500 ₽"


# ---------- 3. Сумма и разность ----------
@pytest.mark.parametrize("a, b, expected", [
    (5, 3, (8, 2)),
    (0, 0, (0, 0)),
    (-1, 1, (0, -2)),
    (1.5, 0.5, (2.0, 1.0)),
])
def test_sum_and_sub(a, b, expected):
    assert sum_and_sub(a, b) == expected


# ---------- 4. Обработка списка ----------
process_data = [
    ([1, 2, 3, 4], [1, 4, 27, 16]),
    ([2], [4]),
    ([3], [27]),
    ([0], [0]),
    ([-2, -3], [4, -27]),
]

@pytest.mark.parametrize("arr, expected", process_data)
def test_process_list(arr, expected):
    assert process_list(arr) == expected

@pytest.mark.parametrize("arr, expected", process_data)
def test_process_list_gen(arr, expected):
    assert list(process_list_gen(arr)) == expected

def test_process_list_matches_old():
    arr = list(range(100))
    assert process_list(arr) == process_list_old(arr)


# ---------- 5. my_sum ----------
@pytest.mark.parametrize("args, expected", [
    ((1, 2, 3), 6),
    ((), 0),
    ((5,), 5),
    ((1.5, 2.5), 4.0),
    ((-1, 1), 0),
])
def test_my_sum(args, expected):
    assert my_sum(*args) == expected


# ---------- 6. Аргументы командной строки ----------
def test_my_sum_argv_example():
    assert run_argv('my_sum_argv.py', ['1', '2', '3', '4', '5']) == '15'

def test_my_sum_argv_float():
    assert run_argv('my_sum_argv.py', ['1.5', '2']) == '3.5'

def test_my_sum_argv_negative():
    assert run_argv('my_sum_argv.py', ['-5', '2']) == '-3'


# ---------- 7. Сортировка файлов ----------
def test_sort_files_by_extension(tmp_path):
    for name in ['b.txt', 'a.py', 'c.py', 'a.txt', 'b.py', 'c.txt']:
        (tmp_path / name).write_text('x')
    assert sort_files(str(tmp_path)) == ['a.py', 'b.py', 'c.py', 'a.txt', 'b.txt', 'c.txt']

def test_sort_files_ignores_subdirs(tmp_path):
    (tmp_path / 'sub').mkdir()
    (tmp_path / 'a.txt').write_text('x')
    assert sort_files(str(tmp_path)) == ['a.txt']

def test_sort_files_empty_dir(tmp_path):
    assert sort_files(str(tmp_path)) == []


# ---------- 8. Поиск файла ----------
def test_find_file_in_root(tmp_path):
    (tmp_path / 'a.txt').write_text('x')
    assert find_file('a.txt', str(tmp_path)) == str(tmp_path / 'a.txt')

def test_find_file_nested(tmp_path):
    deep = tmp_path / 'one' / 'two'
    deep.mkdir(parents=True)
    (deep / 'f.txt').write_text('x')
    assert find_file('f.txt', str(tmp_path)) == str(deep / 'f.txt')

def test_find_file_not_found(tmp_path):
    assert find_file('nope.txt', str(tmp_path)) is None

def test_first_lines_limit(tmp_path):
    f = tmp_path / 'big.txt'
    f.write_text('\n'.join(str(i) for i in range(10)), encoding='utf-8')
    assert first_lines(str(f)) == ['0', '1', '2', '3', '4']

def test_first_lines_short_file(tmp_path):
    f = tmp_path / 'short.txt'
    f.write_text('a\nb\n', encoding='utf-8')
    assert first_lines(str(f)) == ['a', 'b']


# ---------- 9. Валидация email ----------
@pytest.mark.parametrize("email", [
    'lara@mospolytech.ru',
    'brian-23@mospolytech.ru',
    'britts_54@mospolytech.ru',
    'a@b.c',
])
def test_email_valid(email):
    assert fun(email) is True

@pytest.mark.parametrize("email", [
    'lara@mospolytech.info',   # расширение длиннее 3
    'la.ra@mospolytech.ru',    # точка в имени
    'lara@mos-polytech.ru',    # тире в названии сайта
    'lara@mospolytech.r1',     # цифра в расширении
    'laramospolytech.ru',      # нет @
    'lara@mospolytech',        # нет расширения
    'лара@mospolytech.ru',     # не латиница
])
def test_email_invalid(email):
    assert fun(email) is False

def test_filter_mail():
    emails = ['lara@mospolytech.ru', 'bad', 'brian-23@mospolytech.ru']
    assert filter_mail(emails) == ['lara@mospolytech.ru', 'brian-23@mospolytech.ru']


# ---------- 10. Фибоначчи ----------
@pytest.mark.parametrize("n, expected", [
    (1, [0]),
    (2, [0, 1]),
    (5, [0, 1, 1, 2, 3]),
    (10, [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]),
])
def test_fibonacci(n, expected):
    assert fibonacci(n) == expected

def test_fibonacci_cubes():
    assert list(map(cube, fibonacci(5))) == [0, 1, 1, 8, 27]

def test_cube_negative():
    assert cube(-2) == -8


# ---------- 11. Средние оценки ----------
def test_average_scores_example():
    scores = [(89, 90, 78, 93, 80), (90, 91, 85, 88, 86), (91, 92, 83, 89, 90.5)]
    assert compute_average_scores(scores) == (90.0, 91.0, 82.0, 90.0, 85.5)

def test_average_scores_one_subject():
    assert compute_average_scores([(10, 20, 30)]) == (10.0, 20.0, 30.0)

def test_average_scores_one_student():
    assert compute_average_scores([(60,), (80,)]) == (70.0,)

def test_average_scores_returns_tuple():
    assert isinstance(compute_average_scores([(1, 2), (3, 4)]), tuple)


# ---------- 12. Угол между плоскостями ----------
def test_plane_angle_example():
    a, b, c, d = Point(0, 4, 5), Point(1, 7, 6), Point(0, 5, 9), Point(1, 7, 2)
    assert plane_angle(a, b, c, d) == pytest.approx(8.19, abs=0.01)

def test_plane_angle_right():
    a, b, c, d = Point(0, 0, 0), Point(1, 0, 0), Point(1, 1, 0), Point(1, 1, 1)
    assert plane_angle(a, b, c, d) == pytest.approx(90.0)

def test_plane_angle_same_plane():
    a, b, c, d = Point(0, 0, 0), Point(1, 0, 0), Point(1, 1, 0), Point(0, 1, 0)
    assert plane_angle(a, b, c, d) == pytest.approx(0.0, abs=1e-6)

def test_point_cross():
    p = Point(1, 0, 0).cross(Point(0, 1, 0))
    assert (p.x, p.y, p.z) == (0, 0, 1)

def test_point_dot():
    assert Point(1, 2, 3).dot(Point(4, 5, 6)) == 32

def test_point_sub_and_absolute():
    p = Point(4, 6, 3) - Point(1, 2, 3)   # (3, 4, 0)
    assert p.absolute() == 5


# ---------- 13. Номера телефонов ----------
def test_phone_example():
    assert sort_phone(['07895462130', '89875641230', '9195969878']) == [
        '+7 (789) 546-21-30', '+7 (919) 596-98-78', '+7 (987) 564-12-30']

def test_phone_plus7_prefix():
    assert sort_phone(['+79161234567']) == ['+7 (916) 123-45-67']

def test_phone_no_prefix():
    assert sort_phone(['9161234567']) == ['+7 (916) 123-45-67']

def test_phone_prefix_8():
    assert sort_phone(['89161234567']) == ['+7 (916) 123-45-67']

def test_phone_sort_ignores_prefix():
    # сортировка идёт по самому номеру, а не по префиксу
    assert sort_phone(['89990000000', '+71110000000']) == [
        '+7 (111) 000-00-00', '+7 (999) 000-00-00']


# ---------- 14. Сортировка людей ----------
def test_people_example():
    people = [['Mike', 'Thomson', '20', 'M'],
              ['Robert', 'Bustle', '32', 'M'],
              ['Andria', 'Bustle', '30', 'F']]
    assert name_format(people) == ['Mr. Mike Thomson', 'Ms. Andria Bustle', 'Mr. Robert Bustle']

def test_people_same_age_keeps_order():
    people = [['A', 'X', '20', 'M'], ['B', 'Y', '20', 'F']]
    assert name_format(people) == ['Mr. A X', 'Ms. B Y']

def test_people_age_compared_as_number():
    # как строки '100' < '20', как числа - наоборот
    people = [['Old', 'Man', '100', 'M'], ['Young', 'Guy', '20', 'M']]
    assert name_format(people) == ['Mr. Young Guy', 'Mr. Old Man']

def test_people_one_person():
    assert name_format([['Mary', 'George', '40', 'F']]) == ['Ms. Mary George']


# ---------- 15. Комплексные числа ----------
C, D = Complex(2, 1), Complex(5, 6)

def test_complex_add():
    assert str(C + D) == '7.00+7.00i'

def test_complex_sub():
    assert str(C - D) == '-3.00-5.00i'

def test_complex_mul():
    assert str(C * D) == '4.00+17.00i'

def test_complex_div():
    assert str(C / D) == '0.26-0.11i'

def test_complex_mod():
    assert str(C.mod()) == '2.24+0.00i'
    assert str(D.mod()) == '7.81+0.00i'

def test_complex_real_only_str():
    assert str(Complex(3, 0)) == '3.00+0.00i'

def test_complex_imag_only_str():
    assert str(Complex(0, -2)) == '0.00-2.00i'

def test_complex_div_by_zero():
    with pytest.raises(ZeroDivisionError):
        Complex(1, 1) / Complex(0, 0)


# ---------- 16. Монте-Карло ----------
@pytest.mark.parametrize("r", [1, 2, 5])
def test_circle_mk_close_to_formula(r):
    exact = math.pi * r ** 2
    # при n = 100000 погрешность обычно ~0.2%, допускаем 3%
    assert circle_square_mk(r, 100000) == pytest.approx(exact, rel=0.03)

def test_circle_mk_zero_radius():
    assert circle_square_mk(0, 100) == 0

def test_circle_mk_more_points_more_accurate():
    exact = math.pi
    # усредняем несколько запусков, чтобы тест не зависел от случайности
    small = sum(abs(circle_square_mk(1, 100) - exact) for _ in range(30)) / 30
    big = sum(abs(circle_square_mk(1, 20000) - exact) for _ in range(30)) / 30
    assert big < small


# ---------- 17. Декоратор логирования (опционально) ----------
def test_logger_positional(tmp_path):
    log = tmp_path / 'test.log'

    @function_logger(str(log))
    def greeting_format(name):
        return f'Hello, {name}!'

    assert greeting_format('John') == 'Hello, John!'   # результат функции не меняется
    lines = log.read_text(encoding='utf-8').split('\n')
    assert lines[0] == 'greeting_format'
    assert lines[2] == "('John',)"
    assert lines[3] == 'Hello, John!'

def test_logger_no_return_value(tmp_path):
    log = tmp_path / 'test.log'

    @function_logger(str(log))
    def nothing():
        pass

    nothing()
    lines = log.read_text(encoding='utf-8').split('\n')
    assert lines[2] == '-'

def test_logger_appends(tmp_path):
    log = tmp_path / 'test.log'

    @function_logger(str(log))
    def f(x):
        return x

    f(1)
    f(2)
    lines = log.read_text(encoding='utf-8').split('\n')
    assert lines.count('f') == 2   # имя функции записано два раза - логи дописываются

def test_logger_kwargs(tmp_path):
    log = tmp_path / 'test.log'

    @function_logger(str(log))
    def f(a, b=0):
        return a + b

    f(1, b=2)
    assert "{'b': 2}" in log.read_text(encoding='utf-8')
