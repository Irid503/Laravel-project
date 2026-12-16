import subprocess
import pytest

# Для Windows
INTERPRETER = 'python'

def run_script(filename, input_data=None):
    proc = subprocess.run(
        [INTERPRETER, filename],
        input='\n'.join(input_data if input_data else []),
        capture_output=True,
        text=True,
        check=False
    )
    return proc.stdout.strip()

test_data = {
    'python_if_else': [
        ('1', 'Weird'),
        ('4', 'Not Weird'),
        ('3', 'Weird'),
        ('6','Weird'),
        ('22', 'Not Weird'),
        ('2', 'Not Weird'),      # нижняя граница диапазона 2-5
        ('5', 'Weird'),          # нечётное в диапазоне 2-5
        ('20', 'Weird'),         # верхняя граница диапазона 6-20
        ('21', 'Weird'),         # нечётное больше 20
        ('100', 'Not Weird'),    # максимальное n
    ],
    'arithmetic_operators': [
        (['1', '2'], ['3', '-1', '2']),
        (['10', '5'], ['15', '5', '50']),
        (['3', '5'], ['8', '-2', '15']),
        (['10000000000', '10000000000'], ['20000000000', '0', '100000000000000000000']),  # большие числа
    ],
    'division': [
        (['3', '5'], ['0', '0.6']),
        (['10', '2'], ['5', '5.0']),
        (['7', '2'], ['3', '3.5']),
        (['-7', '2'], ['-4', '-3.5']),   # отрицательное число
        (['5', '0'], ['Division by zero']),  # деление на ноль
    ],
    'loops': [
        ('1', ['0']),
        ('3', ['0', '1', '4']),
        ('5', ['0', '1', '4', '9', '16']),
        ('20', [str(i * i) for i in range(20)]),
    ],
    'print_function': [
        ('1', '1'),
        ('5', '12345'),
        ('10', '12345678910'),
        ('20', ''.join(str(i) for i in range(1, 21))),
    ],
    'second_score': [
        (['5', '2 3 6 6 5'], '5'),
        (['2', '1 2'], '1'),
        (['4', '5 5 5 4'], '4'),         # максимум повторяется несколько раз
        (['3', '-1 -5 -3'], '-3'),       # отрицательные числа
        (['5', '10 9 8 7 6'], '9'),      # убывающий порядок
    ],
    'nested_list': [
        (['5', 'Harry', '37.21', 'Berry', '37.21', 'Tina', '37.2', 'Akriti', '41', 'Harsh', '39'],
         ['Berry', 'Harry']),
        (['3', 'chi', '20.0', 'beta', '50.0', 'alpha', '50.0'], ['alpha', 'beta']),
        (['2', 'a', '1', 'b', '2'], ['b']),
        (['4', 'a', '5', 'b', '5', 'c', '7', 'd', '6'], ['d']),   # у самой низкой оценки два человека
    ],
    'lists': [
        (['4', 'append 1', 'append 2', 'insert 1 3', 'print'], ['[1, 3, 2]']),
        (['12', 'insert 0 5', 'insert 1 10', 'insert 0 6', 'print', 'remove 6', 'append 9',
          'append 1', 'sort', 'print', 'pop', 'reverse', 'print'],
         ['[6, 5, 10]', '[1, 5, 9, 10]', '[9, 5, 1]']),
        (['2', 'append 5', 'print'], ['[5]']),
        (['5', 'append 3', 'append 3', 'append 1', 'remove 3', 'print'], ['[3, 1]']),  # remove удаляет только первое вхождение
        (['1', 'print'], ['[]']),        # пустой список
    ],
    'swap_case': [
        ('Www.MosPolytech.ru', 'wWW.mOSpOLYTECH.RU'),
        ('Pythonist 2', 'pYTHONIST 2'),
        ('abc', 'ABC'),
        ('ABC', 'abc'),
        ('12345!?', '12345!?'),          # нет букв
    ],
    'split_and_join': [
        ('this is a string', 'this-is-a-string'),
        ('hello', 'hello'),              # одно слово
        ('a b', 'a-b'),
        ('one two three four five', 'one-two-three-four-five'),
    ],
    'anagram': [
        (['listen', 'silent'], 'YES'),
        (['abc', 'abd'], 'NO'),
        (['abc', 'abcd'], 'NO'),         # разная длина
        (['aab', 'abb'], 'NO'),          # те же буквы, но разное количество
        (['a', 'a'], 'YES'),
        (['Abc', 'abc'], 'NO'),          # регистр важен
    ],
    'metro': [
        (['3', '1 5', '2 6', '7 9', '4'], '2'),
        (['2', '1 5', '6 10', '5'], '1'),    # время T совпадает с выходом
        (['2', '1 5', '6 10', '6'], '1'),    # время T совпадает с входом
        (['2', '1 5', '6 10', '20'], '0'),   # никого нет
        (['3', '1 10', '2 10', '3 10', '5'], '3'),  # все внутри
    ],
    'minion_game': [
        (['BANANA'], 'Стюарт 12'),
        (['A'], 'Кевин 1'),
        (['B'], 'Стюарт 1'),
        (['AB'], 'Кевин 2'),             # Кевин: A, AB (2), Стюарт: B (1)
        (['AAB'], 'Кевин 5'),            # Кевин: 3 + 2 = 5, Стюарт: 1
        (['BA'], 'Стюарт 2'),            # Стюарт: B, BA (2), Кевин: A (1)
        (['AAAAAA'], 'Кевин 21'),        # только гласные
        (['AMAM'], 'Кевин 6'),           # A:4 + A:2 = 6, M:3 + M:1 = 4
        (['ABB'], 'Ничья'),              # Кевин 3, Стюарт 2 + 1 = 3
    ],
    'is_leap': [
        ('2000', 'True'),
        ('1900', 'False'),
        ('2024', 'True'),
        ('2023', 'False'),
        ('2100', 'False'),
        ('2400', 'True'),
    ],
    'happiness': [
        (['3 2', '1 5 3', '3 1', '5 7'], '1'),
        (['3 1', '1 1 1', '1', '2'], '3'),       # повторы в массиве
        (['3 1', '2 2 2', '1', '2'], '-3'),      # всё не нравится
        (['2 1', '5 6', '1', '2'], '0'),         # ничего из множеств
        (['4 2', '1 2 3 4', '1 2', '3 4'], '0'), # поровну
    ],
    'pirate_ship': [
        (['50 3', 'gold 10 60', 'silver 20 100', 'bronze 30 120'],
         ['silver 20 100', 'bronze 20 80', 'gold 10 60']),
        (['10 1', 'gold 5 100'], ['gold 5 100']),               # грузоподъёмности хватает с запасом
        (['10 1', 'gold 20 100'], ['gold 10 50']),              # берём половину груза
        (['10 2', 'a 10 30', 'b 10 20'], ['a 10 30']),          # второй не влезает
        (['10 1', 'gold 3 10'], ['gold 3 10']),
        (['5 1', 'tea 3 7'], ['tea 3 7']),
        (['2 1', 'rum 3 10'], ['rum 2 6.67']),                  # дробное значение
    ],
    'matrix_mult': [
        (['2', '1 2', '3 4', '5 6', '7 8'], ['19 22', '43 50']),
        (['2', '1 0', '0 1', '5 6', '7 8'], ['5 6', '7 8']),       # единичная матрица
        (['2', '0 0', '0 0', '5 6', '7 8'], ['0 0', '0 0']),       # нулевая матрица
        (['3', '1 2 3', '4 5 6', '7 8 9', '1 0 0', '0 1 0', '0 0 1'],
         ['1 2 3', '4 5 6', '7 8 9']),
        (['2', '-1 2', '3 -4', '1 1', '1 1'], ['1 1', '-1 -1']),   # отрицательные числа
    ],
}

def test_hello_world():
    assert run_script('hello.py') == 'Hello, World!'

@pytest.mark.parametrize("input_data, expected", test_data['python_if_else'])
def test_python_if_else(input_data, expected):
    assert run_script('python_if_else.py', [input_data]) == expected

@pytest.mark.parametrize("input_data, expected", test_data['arithmetic_operators'])
def test_arithmetic_operators(input_data, expected):
    assert run_script('arithmetic_operators.py', input_data).split('\n') == expected

@pytest.mark.parametrize("input_data, expected", test_data['division'])
def test_division(input_data, expected):
    assert run_script('division.py', input_data).split('\n') == expected

@pytest.mark.parametrize("input_data, expected", test_data['loops'])
def test_loops(input_data, expected):
    assert run_script('loops.py', [input_data]).split('\n') == expected

@pytest.mark.parametrize("input_data, expected", test_data['print_function'])
def test_print_function(input_data, expected):
    assert run_script('print_function.py', [input_data]) == expected

@pytest.mark.parametrize("input_data, expected", test_data['second_score'])
def test_second_score(input_data, expected):
    assert run_script('second_score.py', input_data) == expected

@pytest.mark.parametrize("input_data, expected", test_data['nested_list'])
def test_nested_list(input_data, expected):
    assert run_script('nested_list.py', input_data).split('\n') == expected

@pytest.mark.parametrize("input_data, expected", test_data['lists'])
def test_lists(input_data, expected):
    assert run_script('lists.py', input_data).split('\n') == (expected if expected != [''] else [])

@pytest.mark.parametrize("input_data, expected", test_data['swap_case'])
def test_swap_case(input_data, expected):
    assert run_script('swap_case.py', [input_data]) == expected

@pytest.mark.parametrize("input_data, expected", test_data['split_and_join'])
def test_split_and_join(input_data, expected):
    assert run_script('split_and_join.py', [input_data]) == expected

def test_max_word():
    # в example.txt самое длинное слово - "сосредоточенности"
    assert run_script('max_word.py') == 'сосредоточенности'

def test_price_sum():
    assert run_script('price_sum.py') == '6842.84 5891.06 6810.90'

@pytest.mark.parametrize("input_data, expected", test_data['anagram'])
def test_anagram(input_data, expected):
    assert run_script('anagram.py', input_data) == expected

@pytest.mark.parametrize("input_data, expected", test_data['metro'])
def test_metro(input_data, expected):
    assert run_script('metro.py', input_data) == expected

@pytest.mark.parametrize("input_data, expected", test_data['minion_game'])
def test_minion_game(input_data, expected):
    assert run_script('minion_game.py', input_data) == expected

@pytest.mark.parametrize("input_data, expected", test_data['is_leap'])
def test_is_leap(input_data, expected):
    assert run_script('is_leap.py', [input_data]) == expected

@pytest.mark.parametrize("input_data, expected", test_data['happiness'])
def test_happiness(input_data, expected):
    assert run_script('happiness.py', input_data) == expected

@pytest.mark.parametrize("input_data, expected", test_data['pirate_ship'])
def test_pirate_ship(input_data, expected):
    assert run_script('pirate_ship.py', input_data).split('\n') == expected

@pytest.mark.parametrize("input_data, expected", test_data['matrix_mult'])
def test_matrix_mult(input_data, expected):
    assert run_script('matrix_mult.py', input_data).split('\n') == expected
