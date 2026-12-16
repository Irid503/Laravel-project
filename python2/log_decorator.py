import datetime
import functools


def function_logger(log_path):
    """Пишет в файл: имя функции, время вызова, аргументы,
    результат (или '-') и время завершения."""
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            started = datetime.datetime.now()
            result = func(*args, **kwargs)
            finished = datetime.datetime.now()

            lines = [func.__name__, str(started)]
            if args:
                lines.append(str(args))
            if kwargs:
                lines.append(str(kwargs))
            lines.append("-" if result is None else str(result))
            lines.append(str(finished))
            lines.append(str(finished - started))

            with open(log_path, "a", encoding="utf-8") as log:
                log.write("\n".join(lines) + "\n")
            return result
        return wrapper
    return decorator


if __name__ == "__main__":
    @function_logger("test.log")
    def greeting_format(name):
        return f"Hello, {name}!"

    print(greeting_format("John"))

# 17
