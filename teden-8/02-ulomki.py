# =============================================================================
# Ulomki
# ===========================================================================@=
# Izven razreda sestavite funkcijo `gcd(m, n)`, ki izračuna največji skupni
# delitelj števil `m` in `n`. Zgled:
# 
#     >>> gcd(35, 63)
#     7
# =============================================================================
import math
def gcd(Nika, Marjan):
    while Marjan != 0:
        Nika, Marjan = Marjan, Nika % Marjan 
    return Nika

# ===========================================================================@=
# Definirajte razred `Ulomek`, s katerim predstavimo ulomek. Števec in
# imenovalec sta celi števili, pri čemer je morebiten negativen predznak
# vedno v števcu. Ulomki naj bodo vedno okrajšani. Atributa naj se
# imenujeta `st` in `im`.
# 
# Najprej definirajte konstruktor `__init__(self, st, im)`. Zgled:
# 
#     >>> u = Ulomek(5, 20)
#     >>> u.st
#     1
#     >>> u.im
#     4
# =============================================================================

class Ulomek:
    def __init__(self, st, im):
        Ana = gcd(st, im)
        self.st = st // Ana
        self.im = im // Ana

# ===========================================================================@=
# Definirajte metodo  `__str__`, ki predstavi ulomek z nizom
# oblike `'st/im'`. Zgled:
# 
#     >>> u = Ulomek(5, 20)
#     >>> print(u)
#     1/4
# =============================================================================

    def __str__(self):
        return f"{self.st}/{self.im}"

# ===========================================================================@=
# Definirajte še metodo  `__repr__`, ki predstavi ulomek z nizom
# oblike `'Ulomek(st, im)'`. Zgled:
# 
#     >>> u = Ulomek(5, 20)
#     >>> u
#     Ulomek(1, 4)
# =============================================================================

    def __repr__(self):
        return f"Ulomek({self.st}, {self.im})"

# ===========================================================================@=
# Definirajte metodo  `__eq__(self, other)`, ki vrne `True` če sta dva
# ulomka enaka, in `False` sicer. Zgled:
# 
#     >>> Ulomek(1, 3) == Ulomek(2, 3)
#     False
#     >>> Ulomek(2, 3) == Ulomek(10, 15)
#     True
# =============================================================================

    def __eq__(self, Andrej):
        if self.st == Andrej.st and self.im == Andrej.im:
            return True
        else:
            return False



# ===========================================================================@=
# Definirajte metodo  `__add__(self, other)`, ki vrne vsoto dveh ulomkov.
# Ko definirate to metodo, lahko ulomke seštevate kar z operatorjem `+`.
# Na primer:
# 
#     >>> Ulomek(1, 6) + Ulomek(1, 4)
#     Ulomek(5, 12)
# =============================================================================

    def __add__(self, Lenart):
        Matevž = math.lcm(self.im, 
                          Lenart.im)
        Jožef = Matevž // self.im
        Evridika = Matevž // Lenart.im
        return Ulomek(self.st * Jožef + Lenart.st * Evridika, Matevž)


# ===========================================================================@=
# Definirajte metodo  `__sub__`, ki vrne razliko dveh ulomkov.
# Ko definirate to metodo, lahko ulomke odštevate kar z operatorjem `-`.
# Na primer:
# 
#     >>> Ulomek(1, 4) - Ulomek(1, 6)
#     Ulomek(1, 12)
# =============================================================================

    def __sub__(self, Lojze):
        Gregor = math.lcm(self.im,
                          Lojze.im)
        Nikolaj = self.st * Gregor / self.im
        Katarina = Lojze.st * Gregor / Lojze.im
        return Ulomek(Nikolaj-Katarina, Gregor)

# ===========================================================================@=
# Definirajte metodo  `__mul__`, ki vrne zmnožek dveh ulomkov.
# Ko definirate to metodo, lahko ulomke množite kar z operatorjem `*`.
# Na primer:
# 
#     >>> Ulomek(1, 3) * Ulomek(1, 2)
#     Ulomek(1, 6)
# =============================================================================

    def __mul__(self, other):
        return Ulomek(self.st*other.st, self.im*other.im)

# ===========================================================================@=
# Definirajte metodo  `__truediv__`, ki vrne kvocient dveh
# ulomkov. Ko definirate to metodo, lahko ulomke delite kar z operatorjem
# `/`. Na primer:
# 
#     >>> Ulomek(1, 6) / Ulomek(1, 4)
#     Ulomek(2, 3)
# =============================================================================

    def __truediv__(self, other):
        return Ulomek(self.st * other.im, self.im * other.st)

# ===========================================================================@=
# Izven razreda `Ulomek` definirajte funkcijo `priblizek(n)`, ki vrne
# vsoto $$\frac{1}{0!} + \frac{1}{1!} + \frac{1}{2!} + … + \frac{1}{n!}.$$
# Funkcija naj uporablja razred `Ulomek`. Zgled:
# 
#     >>> priblizek(5)
#     Ulomek(163, 60)
# 
# Ali je izračunana vrednost blizu števila $e$?
# =============================================================================

def priblizek(n):
    frac = Ulomek(0, 1)
    for i in range(n+1):
        frac += Ulomek(1, math.factorial(i))
    return frac







































































































# ============================@= *-*-*-*-*-*-*-* =@============================

"Če vam Python sporoča, da je v tej vrstici sintaktična napaka,"
"se napaka v resnici skriva v zadnjih vrsticah vaše kode."

"Kode od tu naprej NE SPREMINJAJTE!"

import os
import traceback
import urllib.error

_TOMO_I18N_STRINGS = {
    'ERROR_EQUAL': 'Izraz {0} vrne {1!r} instead of {2!r}.',
    'HINT': 'Namig: {}',
}


import dataclasses
import io
import sys
from contextlib import contextmanager
from typing import List, Optional, Tuple


class Check:
    class VisibleStringIO(io.StringIO):
        def read(self, size=None):
            x = io.StringIO.read(self, size)
            print(x, end="")
            return x

        def readline(self, size=None):
            line = io.StringIO.readline(self, size)
            print(line, end="")
            return line

    class TimeoutError(Exception):
        pass

    @dataclasses.dataclass(slots=True)
    class Part:
        solution: str
        description: Optional[str] = None
        template: Optional[str] = None
        test_script: Optional[str] = None
        is_valid: bool = True
        feedback: List[str] = dataclasses.field(default_factory=list)
        secret: List[Tuple[str, Optional[str]]] = dataclasses.field(default_factory=list)

    parts: List[Part] = []
    current_part: Optional[Part] = None
    part_counter: Optional[int] = None
    i18n_strings = globals().get('_TOMO_I18N_STRINGS', {})

    @staticmethod
    def part():
        if Check.part_counter is None:
            Check.part_counter = 0
        else:
            Check.part_counter += 1
        Check.current_part = Check.parts[Check.part_counter]

    @staticmethod
    def feedback(message, *args, **kwargs):
        Check.current_part.feedback.append(message.format(*args, **kwargs))

    @staticmethod
    def error(message, *args, **kwargs):
        Check.current_part.is_valid = False
        Check.feedback(message, *args, **kwargs)

    @staticmethod
    def clean(x, digits=6, typed=False):
        t = type(x)
        if t is float:
            x = round(x, digits)
            # Since -0.0 differs from 0.0 even after rounding,
            # we change it to 0.0 abusing the fact it behaves as False.
            v = x if x else 0.0
        elif t is complex:
            v = complex(
                Check.clean(x.real, digits, typed), Check.clean(x.imag, digits, typed)
            )
        elif t is list:
            v = list([Check.clean(y, digits, typed) for y in x])
        elif t is tuple:
            v = tuple([Check.clean(y, digits, typed) for y in x])
        elif t is dict:
            v = sorted(
                [
                    (Check.clean(k, digits, typed), Check.clean(v, digits, typed))
                    for (k, v) in x.items()
                ]
            )
        elif t is set:
            v = sorted([Check.clean(y, digits, typed) for y in x])
        else:
            v = x
        return (t, v) if typed else v

    @staticmethod
    def secret(x, hint=None, clean=None):
        clean = Check.get("clean", clean)
        Check.current_part.secret.append((str(clean(x)), hint))

    @staticmethod
    def equal(expression, expected_result, clean=None, env=None, update_env=None):
        global_env = Check.init_environment(env=env, update_env=update_env)
        clean = Check.get("clean", clean)
        actual_result = eval(expression, global_env)
        if clean(actual_result) != clean(expected_result):
            Check.error(
                Check.i18n_strings['ERROR_EQUAL'],
                expression,
                actual_result,
                expected_result,
            )
            return False
        else:
            return True

    @staticmethod
    def approx(expression, expected_result, tol=1e-6, env=None, update_env=None):
        try:
            import numpy as np
        except ImportError:
            Check.error("Namestiti morate numpy.")
            return False
        if not isinstance(expected_result, np.ndarray):
            Check.error("Ta funkcija je namenjena testiranju za tip np.ndarray.")

        if env is None:
            env = dict()
        env.update({"np": np})
        global_env = Check.init_environment(env=env, update_env=update_env)
        actual_result = eval(expression, global_env)
        if type(actual_result) is not type(expected_result):
            Check.error(
                "Rezultat ima napačen tip. Pričakovan tip: {}, dobljen tip: {}.",
                type(expected_result).__name__,
                type(actual_result).__name__,
            )
            return False
        exp_shape = expected_result.shape
        act_shape = actual_result.shape
        if exp_shape != act_shape:
            Check.error(
                "Obliki se ne ujemata. Pričakovana oblika: {}, dobljena oblika: {}.",
                exp_shape,
                act_shape,
            )
            return False
        try:
            np.testing.assert_allclose(
                expected_result, actual_result, atol=tol, rtol=tol
            )
            return True
        except AssertionError as e:
            Check.error("Rezultat ni pravilen." + str(e))
            return False

    @staticmethod
    def run(statements, expected_state, clean=None, env=None, update_env=None):
        code = "\n".join(statements)
        statements = "  >>> " + "\n  >>> ".join(statements)
        global_env = Check.init_environment(env=env, update_env=update_env)
        clean = Check.get("clean", clean)
        exec(code, global_env)
        errors = []
        for x, v in expected_state.items():
            if x not in global_env:
                errors.append(
                    "morajo nastaviti spremenljivko {0}, vendar je ne".format(x)
                )
            elif clean(global_env[x]) != clean(v):
                errors.append(
                    "nastavijo {0} na {1!r} namesto na {2!r}".format(
                        x, global_env[x], v
                    )
                )
        if errors:
            Check.error("Ukazi\n{0}\n{1}.", statements, ";\n".join(errors))
            return False
        else:
            return True

    @staticmethod
    @contextmanager
    def in_file(filename, content, encoding=None):
        encoding = Check.get("encoding", encoding)
        with open(filename, "w", encoding=encoding) as f:
            for line in content:
                print(line, file=f)
        old_feedback = Check.current_part.feedback[:]
        yield
        new_feedback = Check.current_part.feedback[len(old_feedback):]
        Check.current_part.feedback = old_feedback
        if new_feedback:
            new_feedback = ["\n    ".join(error.split("\n")) for error in new_feedback]
            Check.error(
                "Pri vhodni datoteki {0} z vsebino\n  {1}\nso se pojavile naslednje napake:\n- {2}",
                filename,
                "\n  ".join(content),
                "\n- ".join(new_feedback),
            )

    @staticmethod
    @contextmanager
    def input(content, visible=None):
        old_stdin = sys.stdin
        old_feedback = Check.current_part.feedback[:]
        try:
            with Check.set_stringio(visible):
                sys.stdin = Check.get("stringio")("\n".join(content) + "\n")
                yield
        finally:
            sys.stdin = old_stdin
        new_feedback = Check.current_part.feedback[len(old_feedback):]
        Check.current_part.feedback = old_feedback
        if new_feedback:
            new_feedback = ["\n  ".join(error.split("\n")) for error in new_feedback]
            Check.error(
                "Pri vhodu\n  {0}\nso se pojavile naslednje napake:\n- {1}",
                "\n  ".join(content),
                "\n- ".join(new_feedback),
            )

    @staticmethod
    def out_file(filename, content, encoding=None):
        encoding = Check.get("encoding", encoding)
        with open(filename, encoding=encoding) as f:
            out_lines = f.readlines()
        equal, diff, line_width = Check.difflines(out_lines, content)
        if equal:
            return True
        else:
            Check.error(
                "Izhodna datoteka {0}\n  je enaka{1}  namesto:\n  {2}",
                filename,
                (line_width - 7) * " ",
                "\n  ".join(diff),
            )
            return False

    @staticmethod
    def output(expression, content, env=None, update_env=None):
        global_env = Check.init_environment(env=env, update_env=update_env)
        old_stdout = sys.stdout
        sys.stdout = io.StringIO()
        too_many_read_requests = False
        try:
            exec(expression, global_env)
        except EOFError:
            too_many_read_requests = True
        finally:
            output = sys.stdout.getvalue().rstrip().splitlines()
            sys.stdout = old_stdout
        equal, diff, line_width = Check.difflines(output, content)
        if equal and not too_many_read_requests:
            return True
        else:
            if too_many_read_requests:
                Check.error("Program prevečkrat zahteva uporabnikov vnos.")
            if not equal:
                Check.error(
                    "Program izpiše{0}  namesto:\n  {1}",
                    (line_width - 13) * " ",
                    "\n  ".join(diff),
                )
            return False

    @staticmethod
    def difflines(actual_lines, expected_lines):
        actual_len, expected_len = len(actual_lines), len(expected_lines)
        if actual_len < expected_len:
            actual_lines += (expected_len - actual_len) * ["\n"]
        else:
            expected_lines += (actual_len - expected_len) * ["\n"]
        equal = True
        line_width = max(
            len(actual_line.rstrip())
            for actual_line in actual_lines + ["Program izpiše"]
        )
        diff = []
        for out, given in zip(actual_lines, expected_lines):
            out, given = out.rstrip(), given.rstrip()
            if out != given:
                equal = False
            diff.append(
                "{0} {1} {2}".format(
                    out.ljust(line_width), "|" if out == given else "*", given
                )
            )
        return equal, diff, line_width

    @staticmethod
    def init_environment(env=None, update_env=None):
        global_env = globals()
        if not Check.get("update_env", update_env):
            global_env = dict(global_env)
        global_env.update(Check.get("env", env))
        return global_env

    @staticmethod
    def generator(
        expression,
        expected_values,
        should_stop=None,
        further_iter=None,
        clean=None,
        env=None,
        update_env=None,
    ):
        from types import GeneratorType

        global_env = Check.init_environment(env=env, update_env=update_env)
        clean = Check.get("clean", clean)
        gen = eval(expression, global_env)
        if not isinstance(gen, GeneratorType):
            Check.error("Izraz {0} ni generator.", expression)
            return False

        try:
            for iteration, expected_value in enumerate(expected_values):
                actual_value = next(gen)
                if clean(actual_value) != clean(expected_value):
                    Check.error(
                        "Vrednost #{0}, ki jo vrne generator {1} je {2!r} namesto {3!r}.",
                        iteration,
                        expression,
                        actual_value,
                        expected_value,
                    )
                    return False
            for _ in range(Check.get("further_iter", further_iter)):
                next(gen)  # we will not validate it
        except StopIteration:
            Check.error("Generator {0} se prehitro izteče.", expression)
            return False

        if Check.get("should_stop", should_stop):
            try:
                next(gen)
                Check.error("Generator {0} se ne izteče (dovolj zgodaj).", expression)
            except StopIteration:
                pass  # this is fine
        return True

    @staticmethod
    def summarize():
        # TODO: update calculating subtask points and stuff
        #if len(subtask_points) != len(Check.parts):
        #    print("Subtask points {} don't match task parts: {}.".format(subtask_points, Check.parts))
        all_valid = True
        for i, part in enumerate(Check.parts):
            if not part.is_valid:
                print("{0}. skupina testov nima veljavne rešitve.".format(i + 1))
                all_valid = False
            else:
                print("{0}. skupina testov ima veljavno rešitev.".format(i + 1))
            for message in part.feedback:
                print("  - {0}".format("\n    ".join(message.splitlines())))
        return all_valid

    settings_stack = [
        {
            "clean": clean.__func__,
            "encoding": None,
            "env": {},
            "further_iter": 0,
            "should_stop": False,
            "stringio": VisibleStringIO,
            "update_env": False,
        }
    ]

    @staticmethod
    def get(key, value=None):
        if value is None:
            return Check.settings_stack[-1][key]
        return value

    @staticmethod
    @contextmanager
    def set(**kwargs):
        settings = dict(Check.settings_stack[-1])
        settings.update(kwargs)
        Check.settings_stack.append(settings)
        try:
            yield
        finally:
            Check.settings_stack.pop()

    @staticmethod
    @contextmanager
    def set_clean(clean=None, **kwargs):
        clean = clean or Check.clean
        with Check.set(clean=(lambda x: clean(x, **kwargs)) if kwargs else clean):
            yield

    @staticmethod
    @contextmanager
    def set_environment(**kwargs):
        env = dict(Check.get("env"))
        env.update(kwargs)
        with Check.set(env=env):
            yield

    @staticmethod
    @contextmanager
    def set_stringio(stringio):
        if stringio is True:
            stringio = Check.VisibleStringIO
        elif stringio is False:
            stringio = io.StringIO
        if stringio is None or stringio is Check.get("stringio"):
            yield
        else:
            with Check.set(stringio=stringio):
                yield

    @staticmethod
    @contextmanager
    def time_limit(timeout_seconds=1):
        from signal import SIGINT, raise_signal
        from threading import Timer

        def interrupt_main():
            raise_signal(SIGINT)

        timer = Timer(timeout_seconds, interrupt_main)
        timer.start()
        try:
            yield
        except KeyboardInterrupt:
            raise Check.TimeoutError
        finally:
            timer.cancel()


import json
import os
import re
import shutil
import urllib.error
import urllib.request
from typing import Any, Dict, List, Optional


if "Check" not in locals():
	from .check import Check


class _Tomo_Submit:
    PART_REGEX = re.compile(
        r"# ={20,}+@=\s*\n"  # beginning of header
        r"(:?\s*#(:? [^\n]*)?\n)+?"  # description
        r"\s*# ={20,}\s*?\n"  # end of header
        r"(?P<solution>.*?)"  # solution
        r"(?=\n\s*# ={20,}@=)",  # beginning of next part
        flags=re.DOTALL | re.MULTILINE,
    )

    @staticmethod
    def extract_submission(source: str, n_parts: int) -> list[Check.Part]:
        parts = [
            Check.Part(
                solution=m.group("solution")
            )
            for m in _Tomo_Submit.PART_REGEX.finditer(source)
        ]
        if len(parts) != n_parts:
            raise ValueError("Invalid format.")
        return parts

    @staticmethod
    def submit_parts(url: str, parts: List['Check.Part'], filename: str, session_data: str):
        submitted_parts = []
        submitted_parts = [{
            "solution": part.solution,
            "local_tests_pass": part.is_valid,  # TODO report status (OK/WA/RTE/TLE)
            "remote_test_results": [x[0] for x in part.secret],  # TODO report status (OK/WA/RTE/TLE)
            "feedback": part.feedback,
            } for part in parts
        ]
        payload = {
            "session_data": session_data,
            "parts": submitted_parts,
            "filename": os.path.basename(filename),
        }
        headers = {"content-type": "application/json"}
        data = json.dumps(payload).encode("utf-8")
        request = urllib.request.Request(url, data=data, headers=headers)
        response = urllib.request.urlopen(request)
        return json.loads(response.read().decode("utf-8"))

    @staticmethod
    def backup(filename: str) -> str:
        backup_filename: Optional[str] = None
        suffix = 1
        while not backup_filename or os.path.exists(backup_filename):
            backup_filename = "{0}.{1}".format(filename, suffix)
            suffix += 1
        shutil.copy(filename, backup_filename)
        return backup_filename

    @staticmethod
    def update_parts(hint_string: str, old_parts: List['Check.Part'], response: Dict[str, Any]):
        for part, feedback in zip(old_parts, response["parts"]):
            part.feedback = feedback["feedback"]
            valid_before = part.is_valid
            part.is_valid = feedback["solved"]
            valid_after = part.is_valid
            if valid_before and not valid_after:
                wa_index = feedback["wa_testcase_idx"]
                hint = part.secret[wa_index][1]
                if hint:
                    part.feedback.append(hint_string.format(hint))






def _tomo_validate_current_file():
    _tomo_user_filename = os.path.abspath(sys.argv[0])
    with open(_tomo_user_filename, 'r', encoding='utf8') as _tomo_user_file:
        _tomo_user_raw_source = _tomo_user_file.read()
    try:
        Check.parts = _Tomo_Submit.extract_submission(_tomo_user_raw_source, 10)
    except ValueError:
        print("Neveljavna oblika datoteke. Ne spreminjaj zadnjega komentarja.")
        exit(1)

    Check.part()
    if Check.current_part.solution:
        try:
            test_data = [
                ('gcd(63, 35)', 7),
                ('gcd(40, 35)', 5),
                ('gcd(40, 19)', 1),
                ('gcd(15, 69)', 3),
                ('gcd(12345, 6789)', 3),
            ]
            for td in test_data:
                if not Check.equal(*td):
                    break
        except Check.TimeoutError:
            Check.error("Dovoljen čas izvajanja presežen.")
        except Exception:
            Check.error(
                "Testi sprožijo izjemo\n  {0}",
                "\n  ".join(traceback.format_exc().split("\n"))[:-2],
            )
    else:
        Check.error("Rešitve ni.")

    Check.part()
    if Check.current_part.solution:
        try:
            test_data = [
                ('Ulomek(5, 1).st', 5),
                ('Ulomek(5, 1).im', 1),
                ('Ulomek(5, 20).st', 1),
                ('Ulomek(5, 20).im', 4),
                ('Ulomek(20, 6).st', 10),
                ('Ulomek(20, 6).im', 3),
                ('Ulomek(5, 7).st', 5),
                ('Ulomek(5, 7).im', 7),
                ('Ulomek(7, 5).st', 7),
                ('Ulomek(7, 5).im', 5),
                ('Ulomek(-7, 5).st', -7),
                ('Ulomek(-7, 5).im', 5),
                ('Ulomek(-7, -5).st', 7),
                ('Ulomek(-7, -5).im', 5),
                ('Ulomek(0, 7).st', 0),
                ('Ulomek(0, 7).im', 1),
                ('Ulomek(40, -60).im', 3),
                ('Ulomek(40, -60).st', -2),
            ]
            for td in test_data:
                if not Check.equal(*td):
                    break
        except Check.TimeoutError:
            Check.error("Dovoljen čas izvajanja presežen.")
        except Exception:
            Check.error(
                "Testi sprožijo izjemo\n  {0}",
                "\n  ".join(traceback.format_exc().split("\n"))[:-2],
            )
    else:
        Check.error("Rešitve ni.")

    Check.part()
    if Check.current_part.solution:
        try:
            test_data = [
                ('str(Ulomek(20, 6))', '10/3'),
                ('str(Ulomek(0, 113))', '0/1'),
                ('str(Ulomek(40, -60))', '-2/3'),
                ('str(Ulomek(5, 20))', '1/4'),
                ('str(Ulomek(5, 7))', '5/7'),
                ('str(Ulomek(7, 5))', '7/5'),
                ('str(Ulomek(-7, 5))', '-7/5'),
                ('str(Ulomek(7, -5))', '-7/5'),
                ('str(Ulomek(-7, -5))', '7/5'),
            ]
            for td in test_data:
                if not Check.equal(*td):
                    break
        except Check.TimeoutError:
            Check.error("Dovoljen čas izvajanja presežen.")
        except Exception:
            Check.error(
                "Testi sprožijo izjemo\n  {0}",
                "\n  ".join(traceback.format_exc().split("\n"))[:-2],
            )
    else:
        Check.error("Rešitve ni.")

    Check.part()
    if Check.current_part.solution:
        try:
            test_data = [
                ('repr(Ulomek(20, 6))', 'Ulomek(10, 3)'),
                ('repr(Ulomek(0, 226))', 'Ulomek(0, 1)'),
                ('repr(Ulomek(40, -60))', 'Ulomek(-2, 3)'),
                ('repr(Ulomek(5, 20))', 'Ulomek(1, 4)'),
                ('repr(Ulomek(5, 7))', 'Ulomek(5, 7)'),
                ('repr(Ulomek(7, 5))', 'Ulomek(7, 5)'),
                ('repr(Ulomek(-7, 5))', 'Ulomek(-7, 5)'),
                ('repr(Ulomek(7, -5))', 'Ulomek(-7, 5)'),
                ('repr(Ulomek(-7, -5))', 'Ulomek(7, 5)'),
            ]
            for td in test_data:
                if not Check.equal(*td):
                    break
        except Check.TimeoutError:
            Check.error("Dovoljen čas izvajanja presežen.")
        except Exception:
            Check.error(
                "Testi sprožijo izjemo\n  {0}",
                "\n  ".join(traceback.format_exc().split("\n"))[:-2],
            )
    else:
        Check.error("Rešitve ni.")

    Check.part()
    if Check.current_part.solution:
        try:
            test_data = [
                ('Ulomek(1, 3) == Ulomek(2, 3)', False),
                ('Ulomek(2, 3) == Ulomek(10, 15)', True),
                ('Ulomek(0, 3) == Ulomek(0, 2215)', True),
                ('Ulomek(20, 6) == Ulomek(10, 3)', True),
                ('Ulomek(-10, 3) == Ulomek(10, 3)', False),
                ('Ulomek(10, -3) == Ulomek(10, 3)', False),
                ('Ulomek(1, 4) == Ulomek(4, 1)', False),
                ('Ulomek(20, 6) == Ulomek(10, 3)', True),
                ('Ulomek(40, -60) == Ulomek(-2, 3)', True),
                ('Ulomek(5, 20) == Ulomek(1, 4)', True),
                ('Ulomek(5, 7) == Ulomek(5, 7)', True),
                ('Ulomek(7, 5) == Ulomek(7, 5)', True),
                ('Ulomek(-7, 5) == Ulomek(-7, 5)', True),
                ('Ulomek(7, -5) == Ulomek(-7, 5)', True),
                ('Ulomek(-7, -5) == Ulomek(7, 5)', True),
                ('Ulomek(99999, 100000) == Ulomek(99998, 99999)', False),
            ]
            for td in test_data:
                if not Check.equal(*td):
                    break
        except Check.TimeoutError:
            Check.error("Dovoljen čas izvajanja presežen.")
        except Exception:
            Check.error(
                "Testi sprožijo izjemo\n  {0}",
                "\n  ".join(traceback.format_exc().split("\n"))[:-2],
            )
    else:
        Check.error("Rešitve ni.")

    Check.part()
    if Check.current_part.solution:
        try:
            test_data = [
                ('Ulomek(1, 6) + Ulomek(1, 4)', Ulomek(5, 12)),
                ('Ulomek(1, -6) + Ulomek(-1, 4)', Ulomek(-5, 12)),
                ('Ulomek(1, 6) + Ulomek(-1, 4)', Ulomek(-1, 12)),
                ('Ulomek(1, -6) + Ulomek(1, 4)', Ulomek(1, 12)),
                ('Ulomek(1, 6) + Ulomek(1, 6)', Ulomek(1, 3)),
                ('Ulomek(1, 6) + Ulomek(-1, 6)', Ulomek(0, 1)),
                ('Ulomek(60, 1) + Ulomek(-1, 60)', Ulomek(3599, 60)),
                ('Ulomek(1, 2014) + Ulomek(1, 2015)', Ulomek(4029, 4058210)),
                ('Ulomek(1, 2014) + Ulomek(1, -2015)', Ulomek(1, 4058210)),
                ('Ulomek(757, 3000) + Ulomek(743, 3000)', Ulomek(1, 2)),
                ('Ulomek(1009, 2022) + Ulomek(1013, 2022)', Ulomek(1, 1)),
            ]
            for td in test_data:
                if not Check.equal(*td):
                    break
        except Check.TimeoutError:
            Check.error("Dovoljen čas izvajanja presežen.")
        except Exception:
            Check.error(
                "Testi sprožijo izjemo\n  {0}",
                "\n  ".join(traceback.format_exc().split("\n"))[:-2],
            )
    else:
        Check.error("Rešitve ni.")

    Check.part()
    if Check.current_part.solution:
        try:
            test_data = [
                ('Ulomek(1, 6) - Ulomek(1, 4)', Ulomek(-1, 12)),
                ('Ulomek(1, 4) - Ulomek(1, 6)', Ulomek(1, 12)),
                ('Ulomek(3, 6) - Ulomek(1, 6)', Ulomek(1, 3)),
                ('Ulomek(1, -6) - Ulomek(-1, 4)', Ulomek(1, 12)),
                ('Ulomek(1, 6) - Ulomek(-1, 4)', Ulomek(5, 12)),
                ('Ulomek(1, -6) - Ulomek(1, 4)', Ulomek(-5, 12)),
                ('Ulomek(1, 6) - Ulomek(1, 6)', Ulomek(0, 1)),
                ('Ulomek(1, 6) - Ulomek(-1, 6)', Ulomek(1, 3)),
                ('Ulomek(60, 1) - Ulomek(-1, 60)', Ulomek(3601, 60)),
                ('Ulomek(1, 2014) - Ulomek(1, 2015)', Ulomek(1, 4058210)),
                ('Ulomek(1, 2014) - Ulomek(1, -2015)', Ulomek(4029, 4058210)),
                ('Ulomek(757, 3000) - Ulomek(743, 3000)', Ulomek(7, 1500)),
                ('Ulomek(2003, 1980) - Ulomek(1013, 1980)', Ulomek(1, 2)),
            ]
            for td in test_data:
                if not Check.equal(*td):
                    break
        except Check.TimeoutError:
            Check.error("Dovoljen čas izvajanja presežen.")
        except Exception:
            Check.error(
                "Testi sprožijo izjemo\n  {0}",
                "\n  ".join(traceback.format_exc().split("\n"))[:-2],
            )
    else:
        Check.error("Rešitve ni.")

    Check.part()
    if Check.current_part.solution:
        try:
            test_data = [
                ('Ulomek(1, 3) * Ulomek(1, 2)', Ulomek(1, 6)),
                ('Ulomek(1, 6) * Ulomek(1, 4)', Ulomek(1, 24)),
                ('Ulomek(4, 9) * Ulomek(3, 2)', Ulomek(2, 3)),
                ('Ulomek(1, -6) * Ulomek(-1, 4)', Ulomek(1, 24)),
                ('Ulomek(1, 6) * Ulomek(-1, 4)', Ulomek(-1, 24)),
                ('Ulomek(1, -6) * Ulomek(1, 4)', Ulomek(-1, 24)),
                ('Ulomek(757, 3000) * Ulomek(743, 3000)', Ulomek(562451, 9000000)),
                ('Ulomek(60, 1) * Ulomek(-1, 60)', Ulomek(-1, 1)),
                ('Ulomek(25857, 160930) * Ulomek(277970, 33813)', Ulomek(247, 187)),
                ('Ulomek(25857, 1) * Ulomek(277970, 1)', Ulomek(7187470290, 1)),
            ]
            for td in test_data:
                if not Check.equal(*td):
                    break
        except Check.TimeoutError:
            Check.error("Dovoljen čas izvajanja presežen.")
        except Exception:
            Check.error(
                "Testi sprožijo izjemo\n  {0}",
                "\n  ".join(traceback.format_exc().split("\n"))[:-2],
            )
    else:
        Check.error("Rešitve ni.")

    Check.part()
    if Check.current_part.solution:
        try:
            test_data = [
                ('Ulomek(1, 6) / Ulomek(1, 4)', Ulomek(2, 3)),
                ('Ulomek(4, 9) / Ulomek(2, 3)', Ulomek(2, 3)),
                ('Ulomek(1, -6) / Ulomek(-1, 4)', Ulomek(2, 3)),
                ('Ulomek(1, 6) / Ulomek(-1, 4)', Ulomek(-2, 3)),
                ('Ulomek(1, -6) / Ulomek(1, 4)', Ulomek(-2, 3)),
                ('Ulomek(757, 3000) / Ulomek(743, 3000)', Ulomek(757, 743)),
                ('Ulomek(757, 3000) / Ulomek(3000, 743)', Ulomek(562451, 9000000)),
                ('Ulomek(60, 1) / Ulomek(-60, 1)', Ulomek(-1, 1)),
                ('Ulomek(160930, 25857) / Ulomek(277970, 33813)', Ulomek(187, 247)),
                ('Ulomek(25857, 1) / Ulomek(277970, 1)', Ulomek(25857, 277970)),
                ('Ulomek(25857, 1) / Ulomek(1, 277970)', Ulomek(7187470290, 1)),
            ]
            for td in test_data:
                if not Check.equal(*td):
                    break
        except Check.TimeoutError:
            Check.error("Dovoljen čas izvajanja presežen.")
        except Exception:
            Check.error(
                "Testi sprožijo izjemo\n  {0}",
                "\n  ".join(traceback.format_exc().split("\n"))[:-2],
            )
    else:
        Check.error("Rešitve ni.")

    Check.part()
    if Check.current_part.solution:
        try:
            test_data = [
                ('priblizek(3)', Ulomek(8, 3)),
                ('priblizek(1)', Ulomek(2, 1)),
                ('priblizek(0)', Ulomek(1, 1)),
                ('priblizek(5)', Ulomek(163, 60)),
                ('priblizek(10)', Ulomek(9864101, 3628800)),
                ('priblizek(20)', Ulomek(6613313319248080001, 2432902008176640000)),
            ]
            for td in test_data:
                if not Check.equal(*td):
                    break
        except Check.TimeoutError:
            Check.error("Dovoljen čas izvajanja presežen.")
        except Exception:
            Check.error(
                "Testi sprožijo izjemo\n  {0}",
                "\n  ".join(traceback.format_exc().split("\n"))[:-2],
            )
    else:
        Check.error("Rešitve ni.")

    print("Shranjujem rešitve na strežnik... ", end="")
    try:
        _tomo_url = "https://kokoska.fmf.uni-lj.si/tomo/submit/"
        _tomo_session_data = ""
        _tomo_response = _Tomo_Submit.submit_parts(_tomo_url, Check.parts, _tomo_user_filename, _tomo_session_data)
    except urllib.error.URLError:
        _tomo_error_message = (
            "\n"
            "-------------------------------------------------------------------\n"
            "PRI SHRANJEVANJU JE PRIŠLO DO NAPAKE!\n"
            "Preberite napako in poskusite znova ali se posvetujte z asistentom.\n"
            "-------------------------------------------------------------------\n"
        )
        print(_tomo_error_message)
        traceback.print_exc()
        print(_tomo_error_message)
        sys.exit(0)
    else:
        print("Rešitve so shranjene.")
        if "update" in _tomo_response:
            print("Posodabljam datoteko... ", end="")
            _tomo_backup_filename = _Tomo_Submit.backup(_tomo_user_filename)
            with open(__file__, "wb") as _tomo_f:
                _tomo_f.write(_tomo_response["update"].encode())
            print("Prejšnja datoteka je bila preimenovana v {0}.".format(_tomo_backup_filename))
            print("Če se datoteka ni osvežila v tvojem urejevalniku, jo zapri in ponovno odpri.")
        else:
            _Tomo_Submit.update_parts(Check.i18n_strings['HINT'], Check.parts, _tomo_response)
    Check.summarize()


if __name__ == "__main__":
    _tomo_validate_current_file()
