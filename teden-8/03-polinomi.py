# =============================================================================
# Polinomi
#
# Definirajte razred `Polinom`, s katerim predstavimo polinom v
# spremenljivki $x$. Polinom predstavimo s seznamom njegovih koeficientov,
# kjer je $k$-ti element seznama koeficient pri $x^k$.
# 
# Na primer, polinom $x^3 + 2x + 7$ predstavimo s `Polinom([7, 2, 0, 1])`.
# Razmislite, kaj predstavlja `Polinom([])`. Zadnji koeficient v seznamu
# mora biti neničelen.
# ===========================================================================@=
# Sestavite konstruktor `__init__(self, koef)`, ki nastavi objektu
# nastavi atribut `koef` (koeficienti polinoma). Zgled:
# 
#     >>> p = Polinom([7, 2, 0, 1])
#     >>> p.koef
#     [7, 2, 0, 1]
# 
# _Pozor_: Če kasneje spremenimo seznam, ki smo ga kot argument podali
# konstruktorju, se koeficienti polinoma ne smejo premeniti. Seznama,
# ki smo ga podali kot argument, konstruktor prav tako ne sme spremeninjati.
# Zgled:
# 
#     >>> l = [2, 0, 1]
#     >>> p = Polinom(l)
#     >>> l.append(3)
#     >>> p.koef
#     [2, 0, 1]
# =============================================================================

import math
from itertools import zip_longest as zl
class Polinom:
    def __init__(self, l):
        coeffs = list(l)
        while coeffs and coeffs[-1] == 0:
            coeffs.pop()
        self.coefficients = coeffs

    @property 
    def koef(self):
        return self.coefficients



# ===========================================================================@=
# Sestavite metodo `stopnja`, ki vrne stopnjo polinoma. Zgled:
# 
#     >>> p = Polinom([7, 2, 0, 1])
#     >>> p.stopnja()
#     3
# 
# _Opomba_: Za razpravo glede stopnje ničelnega polinoma glejte [članek
# na Wikipediji](http://en.wikipedia.org/wiki/Degree_of_a_polynomial#Degree_of_the_zero_polynomial).
# =============================================================================

    def stopnja(self):
        l = len(self.coefficients) - 1
        if l < 0:
            return - math.inf
        return l

# ===========================================================================@=
# Sestavite metodo `__repr__`, ki vrne niz oblike
# `'Polinom([a_0, …, a_n])'`, kjer so `a_0, …, a_n` koeficienti polinoma.
# Zgled:
# 
#     >>> p = Polinom([5, 0, 1])
#     >>> p
#     Polinom([5, 0, 1])
# =============================================================================

    def __repr__(self):
        return f"Polinom({self.coefficients})"

# ===========================================================================@=
# Sestavite metodo `__eq__(self, other)` za primerjanje polinomov. Zgled:
# 
#     >>> Polinom([3, 2, 0, 1]) == Polinom([3, 2])
#     False
#     >>> Polinom([3, 2, 1, 0]) == Polinom([3, 2, 1])
#     True
# =============================================================================

    def __eq__(self, other):
        if self.koef == other.koef:
            return True
        return False

# ===========================================================================@=
# Sestavite metodo `__call__(self, x)`, ki izračuna in vrne vrednost
# polinoma v `x`. Pri izračunu vrednosti uporabite Hornerjev algoritem.
# Če definiramo metodo `__call__`, objekt postane "klicljiv" (tj. lahko
# ga kličemo, kakor da bi bil funkcija). Zgled:
# 
#     >>> p = Polinom([3, 2, 0, 1])
#     >>> p(1)
#     6
#     >>> p(-3)
#     -30
#     >>> p(0.725)
#     4.8310781249999994
# =============================================================================

    def __call__(self, x):
        coefs = self.koef
        if x == 0:
            return coefs[0]
        num = 0
        for c in coefs[::-1]:
            num += c
            num *= x
        return num / x


# ===========================================================================@=
# Sestavite metodo `__add__(self, other)` za seštevanje polinomov. Metoda
# naj sestavi in vrne nov objekt razreda `Polinom`, ki bo vsota polinomov
# `self` in `other`. Zgled:
# 
#     >>> Polinom([1, 0, 1]) + Polinom([4, 2])
#     Polinom([5, 2, 1])
# 
# _Pozor_: Pri seštevanju se lahko zgodi, da se nekateri koeficienti
# pokrajšajo: $(x^3 + 2x + 7) + (-x^3 - 2x + 10) = 17$.
# =============================================================================

    def __add__(self, other):
        return Polinom([x+y for x, y in zl(self.koef, other.koef, fillvalue=0)])

# ===========================================================================@=
# Sestavite metodo `__mul__` za množenje polinomov. Metoda
# naj sestavi in vrne nov objekt razreda `Polinom`, ki bo produkt polinomov.
# Zgled:
# 
#     >>> Polinom([1, 0, 1]) * Polinom([4, 2])
#     Polinom([4, 2, 4, 2])
# =============================================================================

    def __mul__(self, other):
        l = []
        for i, v in enumerate(self.koef):
            for j, k in enumerate(other.koef):
                indx = j+i
                prod = v*k
                if indx < len(l):
                    l[indx] += prod
                else:
                    l.append(prod)

        return Polinom(l)
# ===========================================================================@=
# Sestavite metodo `odvod(self, k)`, sestavi in vrne nov polinom, ki bo
# $k$-ti odvod polinoma `self`. Argument `k` naj ima privzeto vrednost 1.
# Zgled:
# 
#     >>> p = Polinom([5, 1, 4, -3, 5, -1])
#     >>> p.odvod()
#     Polinom([1, 8, -9, 20, -5])
#     >>> p.odvod(2)
#     Polinom([8, -18, 60, -20])
# =============================================================================

    def odvod(self, k=1):
        pol_in = self.koef
        for i in range(k):
            pol_out = []
            for i in range(1, len(pol_in), 1):
                pol_out.append(i * pol_in[i])
            pol_in = pol_out
        return Polinom(pol_in)


# ===========================================================================@=
# Sestavite metodo `__str__`, ki predstavi polinom v čitljivi obliki,
# kot kaže primer:
# 
#     >>> p = Polinom([5, 1, 4, -3, 5, -1])
#     -x^5 + 5x^4 - 3x^3 + 4x^2 + x + 5
# 
# Za niz, ki ga funkcija vrne, naj velja naslednje:
# 
# * Polinom je sestavljen iz monomov oblike `ax^k`, kjer je `a` ustrezen
#   koeficient.
# * Monomi so med seboj povezani z znaki `+`; pred in za plusom je po en
#   presledek.
# * Namesto `x^1` bomo pisali samo `x`, `x^0` pa bomo izpustili in pisali
#   samo koeficient.
# * Če je koeficient 1, bomo namesto `1x^k` pisali `x^k`. Če je -1, bomo
#   namesto `-1x^k` pisali `-x^k`. To ne velja za prosti člen.
# * Če je koeficient negativen, bomo pri združevanju monomov uporabili
#   znak `-` namesto znaka `+`. Torej, namesto `ax^m + -bx^n` bomo pisali
#   `ax^m - bx^n`. To ne velja za vodilni člen.
# * Če je koeficient 0, bomo monom izpustili. To pravilo ne velja za
#   ničelni polinom.
# =============================================================================

    def __str__(self):
        k = self.koef
        if k ==[]:
            return "0"
        s_out = f""
        if len(k) == 1:
            return str(k[0])
        for i in range(len(k) -1, 1, -1):
            n = abs(k[i])
            if k[i] == 1:
                s_out += f"+ x^{i} "
            elif k[i] == 0:
                pass
            elif k[i] > 0:
                s_out += f"+ {n}x^{i} "
            elif k[i] == -1:
                s_out += f"- x^{i} "
            else:
                s_out += f"- {n}x^{i} "
        if k[1] == 1:
                s_out += f"+ x "
        elif k[1] == 0:
            pass
        elif k[1] > 0:
            s_out += f"+ {k[1]}x "
        elif k[1] == -1:
            s_out += f"- x "
        else:
            s_out += f"- {abs(k[1])}x "



        if k[0] > 0:
            s_out += f"+ {k[0]}"
        elif k[0] < 0:
            s_out += f"- {abs(k[0])}"
            
        s_out = s_out[2:]
        if k[-1] < 0:
            s_out = "-" + s_out

        return s_out.rstrip(" ")








































































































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
        Check.parts = _Tomo_Submit.extract_submission(_tomo_user_raw_source, 9)
    except ValueError:
        print("Neveljavna oblika datoteke. Ne spreminjaj zadnjega komentarja.")
        exit(1)

    Check.part()
    if Check.current_part.solution:
        try:
            test_data = [
                ('Polinom([1, 2, 3]).koef', [1, 2, 3]),
                ('Polinom([1, 2, 0, 0]).koef', [1, 2]),
                ('Polinom([0, 0, 0, 0]).koef', []),
                ('Polinom([0, 0, 0, 0, 0, 0, 0, 7]).koef', [0, 0, 0, 0, 0, 0, 0, 7]),
            ]
            additional_tests = [
                (["l = [1, 2, 3, 0, 0, 0]",
                  "p = Polinom(l)",
                  "k = p.koef"],
                 {'l': [1, 2, 3, 0, 0, 0],
                  'k': [1, 2, 3]}),
                (["l = [1, 2, 3, 0, 0, 0]",
                  "p = Polinom(l)",
                  "l.extend([13, 14, 15])",
                  "k = p.koef"],
                 {'l': [1, 2, 3, 0, 0, 0, 13, 14, 15],
                  'k': [1, 2, 3]}),
                (["l = [1, 2, 3]",
                  "p = Polinom(l)",
                  "del l[-1]",
                  "del l[-1]", 
                  "k = p.koef"],
                 {'l': [1],
                  'k': [1, 2, 3]}),
            ]
            vse_ok = True
            for td in test_data:
                if not Check.equal(*td):
                    vse_ok = False
                    break
            if vse_ok:
                for td in additional_tests:
                    if Check.run(*td):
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
                ('Polinom([7, 2, 0, 1]).stopnja()', 3),
                ('Polinom([1, 2, 3]).stopnja()', 2),
                ('Polinom([1, 2, 3, 4, 5, 13, -22]).stopnja()', 6),
                ('Polinom([1]).stopnja()', 0),
                ('Polinom([]).stopnja()', float('-inf')),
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
                ('repr(Polinom([1, 2, 3]))', "Polinom([1, 2, 3])"),
                ('repr(Polinom([1, 2, 3, 0, 0]))', "Polinom([1, 2, 3])"),
                ('repr(Polinom([]))', "Polinom([])"),
                ('repr(Polinom([0, 0]))', "Polinom([])"),
                ('repr(Polinom([1, 3]))', "Polinom([1, 3])"),
                ('repr(Polinom([7]))', "Polinom([7])"),
                ('repr(Polinom([1, -2, 3, -1]))', "Polinom([1, -2, 3, -1])"),
                ('repr(Polinom([1, 0, 0, -1]))', "Polinom([1, 0, 0, -1])"),
                ('repr(Polinom([0, 0, 0, -5]))', "Polinom([0, 0, 0, -5])"),
                ('repr(Polinom([-1, 2, -3, 1]))', "Polinom([-1, 2, -3, 1])"),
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
                ('Polinom([1, 2, 3]) == Polinom([1, 2, 3, 0, 0])', True),
                ('Polinom([3, 2, 1, 0]) == Polinom([3, 2])', False),
                ('Polinom([3, 2, 1, 0]) == Polinom([3, 2, 1])', True),
                ('Polinom([1, 2, 3]) != Polinom([0, 1, 2, 3])', True),
                ('Polinom([1, 2, 3]) == Polinom([3, 2, 1])', False),
                ('Polinom([]) == Polinom([3, 2, 1])', False),
                ('Polinom([]) == Polinom([0])', True),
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
                ('Polinom([3, 2, 0, 1])(1)', 6),
                ('Polinom([1, 1, 1, 1, 1, 1, 1, 1, 1])(0)', 1),
                ('Polinom([1, 1, 1, 1, 1, 1, 1, 1, 1])(1)', 9),
                ('Polinom([1, 1, 1, 1, 1, 1, 1, 1, 1])(3)', 9841),
                ('Polinom([3, 2, 0, 1])(-3)', -30),
                ('Polinom([3, 2, 0, 1])(0.725)', 4.8310781249999994),
                ('Polinom([])(1337)', 0),
                ('Polinom([])(-666)', 0),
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
                ('Polinom([1, 2, 3, 0, 0, 0, 0, 7]) + Polinom([4, 5])', Polinom([5, 7, 3, 0, 0, 0, 0, 7])),
                ('Polinom([1, 2, 3]) + Polinom([4, 5, 0, 0, 0, 0, 0, 0, -1])', Polinom([5, 7, 3, 0, 0, 0, 0, 0, -1])),
                ('Polinom([1, 2, 3]) + Polinom([4, 5])', Polinom([5, 7, 3])),
                ('Polinom([1, 0, 1]) + Polinom([4, 2])', Polinom([5, 2, 1])),
                ('Polinom([1, 2, 3]) + Polinom([-1, -2])', Polinom([0, 0, 3])),
                ('Polinom([1, 2, 3]) + Polinom([0, 0, -3])', Polinom([1, 2])),
            ]
            additional_tests = [
                (["p = Polinom([1, 2, 3])",
                  "q = Polinom([1, 2, 3, 4, 5, 6, 7])",
                  "r = p + q",
                  "p_koef, q_koef = p.koef, q.koef"],
                 {'r': Polinom([2, 4, 6, 4, 5, 6, 7]),
                  'p_koef': [1, 2, 3],
                  'q_koef': [1, 2, 3, 4, 5, 6, 7]}),
            ]
            vse_ok = True
            for td in test_data:
                if not Check.equal(*td):
                    vse_ok = False
                    break
            if vse_ok:
                for td in additional_tests:
                    if Check.run(*td):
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
                ('Polinom([1, 0, 1]) * Polinom([4, 2])', Polinom([4, 2, 4, 2])),
                ('Polinom([0, 0, 0, 0, 0, 0, 1]) * Polinom([0, 0, 0, 0, 0, 0, 1])',
                 Polinom([0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1])),
                ('Polinom([1, 0, 1]) * Polinom([])', Polinom([])),
                ('Polinom([]) * Polinom([4, 2])', Polinom([])),
                ('Polinom([]) * Polinom([])', Polinom([])),
                ('Polinom([1, 2, 3]) * Polinom([2])', Polinom([2, 4, 6])),
                ('Polinom([1, 2, 1]) * Polinom([1, 1])', Polinom([1, 3, 3, 1])),
                ('Polinom([1, 2, 1, 3, 1]) * Polinom([1, 1, 5, 4, 3, 1])', Polinom([1, 3, 8, 18, 20, 27, 22, 14, 6, 1])),
                ('Polinom([1, 2, 3]) * Polinom([0, 0, 0])', Polinom([])),
            ]
            additional_tests = [
                (["p = Polinom([1, 2, 3])",
                  "q = Polinom([1, 2, 3, 4, 5, 6, 7])",
                  "r = p * q",
                  "p_koef, q_koef = p.koef, q.koef"],
                 {'r': Polinom([1, 4, 10, 16, 22, 28, 34, 32, 21]),
                  'p_koef': [1, 2, 3],
                  'q_koef': [1, 2, 3, 4, 5, 6, 7]}),
            ]
            vse_ok = True
            for td in test_data:
                if not Check.equal(*td):
                    vse_ok = False
                    break
            if vse_ok:
                for td in additional_tests:
                    if Check.run(*td):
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
                ('Polinom([5, 1, 4, -3, 5, -1]).odvod()', Polinom([1, 8, -9, 20, -5])),
                ('Polinom([5, 1, 4, -3, 5, -1]).odvod(2)', Polinom([8, -18, 60, -20])),
                ('Polinom([1, 2, 3]).odvod()', Polinom([2, 6])),
                ('Polinom([3, 2, 1, 0, 1, 2, 3]).odvod()', Polinom([2, 2, 0, 4, 10, 18])),
                ('Polinom([0, 0, 0, 0, 0, 0, 0, 0, 1]).odvod()',  Polinom([0, 0, 0, 0, 0, 0, 0, 8])),
                ('Polinom([5, 4, 3, 2, 1]).odvod()', Polinom([4, 6, 6, 4])),
                ('Polinom([1]).odvod()', Polinom([])),
                ('Polinom([]).odvod()', Polinom([])),
                ('Polinom([5, 4, 3, 2, 1]).odvod(0)', Polinom([5, 4, 3, 2, 1])),
                ('Polinom([1]).odvod(0)', Polinom([1])),
                ('Polinom([1, 2, 3]).odvod(2)', Polinom([6])),
                ('Polinom([3, 2, 1, 0, 1, 2, 3]).odvod(2)', Polinom([2, 0, 12, 40, 90])),
                ('Polinom([0, 0, 0, 0, 0, 0, 0, 0, 1]).odvod(2)', Polinom([0, 0, 0, 0, 0, 0, 56])),
                ('Polinom([1, 2, 3]).odvod(3)', Polinom([])),
                ('Polinom([3, 2, 1, 0, 1, 2, 3]).odvod(3)', Polinom([0, 24, 120, 360])),
                ('Polinom([0, 0, 0, 0, 0, 0, 0, 0, 1]).odvod(3)', Polinom([0, 0, 0, 0, 0, 336])),
                ('Polinom([0, 0, 0, 0, 0, 0, 0, 0, 1]).odvod(8)', Polinom([40320])),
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
                ('str(Polinom([1, 2, 3]))', "3x^2 + 2x + 1"),
                ('str(Polinom([-1, -2, -3]))', "-3x^2 - 2x - 1"),
                ('str(Polinom([-1, -1, 1]))', "x^2 - x - 1"),
                ('str(Polinom([1, 1, -1]))', "-x^2 + x + 1"),
                ('str(Polinom([1, 1, 1, 1, 1, 1, 1, 1]))', 'x^7 + x^6 + x^5 + x^4 + x^3 + x^2 + x + 1'),
                ('str(Polinom([0, 0, 0, 0, 0, 0, 0, 1]))', 'x^7'),
                ('str(Polinom([5, 1, 4, -3, 5, -1]))', "-x^5 + 5x^4 - 3x^3 + 4x^2 + x + 5"),
                ('str(Polinom([1, 3]))', "3x + 1"),
                ('str(Polinom([1, -2, 3, -1]))', "-x^3 + 3x^2 - 2x + 1"),
                ('str(Polinom([1, 0, 0, -1]))', "-x^3 + 1"),
                ('str(Polinom([0, 0, 0, -5]))', "-5x^3"),
                ('str(Polinom([-1, 2, -3, 1]))', "x^3 - 3x^2 + 2x - 1"),
                ('str(Polinom([]))', "0"),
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
