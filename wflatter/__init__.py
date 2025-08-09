from ast import literal_eval
from hashlib import md5
from pathlib import Path
from subprocess import check_output

from sage.all import ZZ, Matrix
from sage.matrix.matrix_integer_dense import Matrix_integer_dense


def matrix_to_string(M: Matrix_integer_dense) -> str:
    return "[[" + "]\n[".join(" ".join(map(str, row)) for row in M) + "]]"


def filename(z: str):
    return "." + md5(z.encode()).hexdigest() + "-lattice.txt"


def flatter[T: Matrix_integer_dense](M: T) -> Matrix_integer_dense:
    """Run flatter on a given lattice."""
    z = matrix_to_string(M)
    lfile = Path(filename(z))
    lfile.write_text(z)
    ret = check_output(["flatter", lfile]).decode()
    lfile.unlink()
    return Matrix(ZZ, literal_eval(ret.replace(" ", ",").replace("\n", ","))[0])


__all__ = ["flatter"]
