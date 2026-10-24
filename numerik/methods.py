from math import isfinite
import itertools


def bisection(f, xi, xu, tolerance_percent=0.5, max_iter=100):
    if round(f(xi), 3) * round(f(xu), 3) > 0:
        raise ValueError("Interval tidak valid: f(Xi) dan f(Xu) harus beda tanda.")

    rows = []
    xr_old = None

    for iteration in range(max_iter + 1):
        f_xi = round(f(xi), 3)
        f_xu = round(f(xu), 3)
        xr   = round((xi + xu) / 2, 3)
        f_xr = round(f(xr), 3)

        if xr_old is None:
            error = None
        else:
            error = round(abs((xr - xr_old) / xr) * 100, 3) if xr != 0 else 0

        rows.append({
            "iteration": iteration,
            "xi": round(xi, 3),
            "xu": round(xu, 3),
            "xr": xr,
            "f_xi": f_xi,
            "f_xu": f_xu,
            "f_xr": f_xr,
            "error": error,
        })

        if error is not None and error <= tolerance_percent:
            break
        if f_xr == 0:
            break

        if f_xi * f_xr < 0:
            xu = xr
        else:
            xi = xr

        xr_old = xr

    return rows


def regula_falsi(f, xi, xu, tolerance_percent=0.5, max_iter=100):
    if round(f(xi), 3) * round(f(xu), 3) > 0:
        raise ValueError("Interval tidak valid: f(Xi) dan f(Xu) harus beda tanda.")

    rows = []
    xr_old = None

    for iteration in range(max_iter + 1):
        f_xi = round(f(xi), 3)
        f_xu = round(f(xu), 3)
        denominator = f_xi - f_xu

        if denominator == 0:
            raise ValueError("Pembagi nol pada rumus Regula Falsi.")

        xr   = round(xu - (f_xu * (xi - xu)) / denominator, 3)
        f_xr = round(f(xr), 3)

        if not isfinite(xr) or not isfinite(f_xr):
            raise ValueError("Hasil iterasi tidak valid.")

        if xr_old is None:
            error = None
        else:
            error = round(abs((xr - xr_old) / xr) * 100, 3) if xr != 0 else 0

        rows.append({
            "iteration": iteration,
            "xi": round(xi, 3),
            "xu": round(xu, 3),
            "xr": xr,
            "f_xi": f_xi,
            "f_xu": f_xu,
            "f_xr": f_xr,
            "error": error,
        })

        if error is not None and error <= tolerance_percent:
            break
        if f_xr == 0:
            break

        if f_xi * f_xr < 0:
            xu = xr
        else:
            xi = xr

        xr_old = xr

    return rows


def newton_raphson(f, f_prime, x0, tolerance_percent=0.5, max_iter=100):
    rows = []
    xn = x0

    for iteration in range(max_iter + 1):
        f_xn       = round(f(xn), 3)
        f_prime_xn = round(f_prime(xn), 3)

        if f_prime_xn == 0:
            raise ValueError(f"f'(x) = 0 pada iterasi {iteration}. Metode gagal.")

        xn1   = round(xn - f_xn / f_prime_xn, 3)
        error = None if iteration == 0 else round(abs((xn1 - xn) / xn1) * 100, 3) if xn1 != 0 else 0

        rows.append({
            "iteration": iteration,
            "xn":        round(xn, 3),
            "f_xn":      f_xn,
            "f_prime_xn": f_prime_xn,
            "xn1":       xn1,
            "error":     error,
        })

        if error is not None and error <= tolerance_percent:
            break
        if f_xn == 0:
            break

        xn = xn1

    return rows


def secant(f, x0, x1, tolerance_percent=0.5, max_iter=100):
    rows = []
    # Iterasi dihitung dari i=1 agar sesuai konsep x_r-1 dan x_r
    xr_min_1 = round(x0, 3)
    xr       = round(x1, 3)

    for iteration in range(1, max_iter + 1):
        f_xr_min_1 = round(f(xr_min_1), 3)
        f_xr       = round(f(xr), 3)
        
        denominator = f_xr - f_xr_min_1
        if denominator == 0:
            raise ValueError(f"Pembagian dengan nol pada iterasi {iteration} karena f(xr) = f(xr-1).")

        xr_plus_1   = round(xr - (f_xr * (xr - xr_min_1)) / denominator, 3)
        f_xr_plus_1 = round(f(xr_plus_1), 3)

        error = round(abs((xr_plus_1 - xr) / xr_plus_1) * 100, 3) if xr_plus_1 != 0 else 0

        rows.append({
            "iteration": iteration,
            "xr_min_1":  xr_min_1,
            "xr":        xr,
            "f_xr_min_1": f_xr_min_1,
            "f_xr":      f_xr,
            "xr_plus_1": xr_plus_1,
            "f_xr_plus_1": f_xr_plus_1,
            "error":     error,
        })

        if error <= tolerance_percent:
            break
        if f_xr_plus_1 == 0:
            break

        xr_min_1 = xr
        xr       = xr_plus_1

    return rows


def _format_num(val):
    if val is None: return "-"
    # Bulatkan ke 3 desimal
    v = round(float(val), 3)
    # Jika bulat, kembalikan integer
    if v.is_integer():
        return int(v)
    return v

def gauss_elimination(A, b):
    n = len(b)
    M = []
    for i in range(n):
        M.append([float(val) for val in A[i]] + [float(b[i])])
    
    steps = []
    def copy_mat(mat):
        return [[_format_num(v) for v in row] for row in mat]
        
    steps.append({
        "title": "Matriks Augmented Awal [A|b]",
        "desc": "Matriks awal yang terbentuk dari koefisien variabel dan nilai konstanta di ruas kanan.",
        "matrix": copy_mat(M),
        "details": None,
        "subst": None
    })
    
    for i in range(n):
        if abs(M[i][i]) < 1e-12:
            for k in range(i+1, n):
                if abs(M[k][i]) > abs(M[i][i]):
                    M[i], M[k] = M[k], M[i]
                    steps.append({
                        "title": f"Pivoting (Tukar Baris {i+1} dengan Baris {k+1})",
                        "desc": f"Karena elemen pivot a_{i+1}{i+1} bernilai 0, maka baris {i+1} ditukar dengan baris {k+1}.",
                        "matrix": copy_mat(M),
                        "details": None,
                        "subst": None
                    })
                    break
            if abs(M[i][i]) < 1e-12:
                raise ValueError("SPL tidak memiliki solusi unik (Matriks Singular / Elemen Diagonal Nol).")
                
        for j in range(i+1, n):
            if abs(M[j][i]) > 1e-12:
                target_val = M[j][i]
                pivot_val = M[i][i]
                factor = target_val / pivot_val
                
                for k in range(i, n+1):
                    M[j][k] -= factor * M[i][k]
                
                # Mengatasi floating point noise
                for k in range(i, n+1):
                    if abs(M[j][k]) < 1e-12: M[j][k] = 0.0

                desc = f"R{j+1} = R{j+1} - ({_format_num(factor)}) * R{i+1}"
                if factor < 0:
                    desc = f"R{j+1} = R{j+1} + ({_format_num(abs(factor))}) * R{i+1}"

                details = {
                    "target_row": j + 1,
                    "target_col": i + 1,
                    "target_val": _format_num(target_val),
                    "pivot_row": i + 1,
                    "pivot_val": _format_num(pivot_val),
                    "factor": _format_num(factor),
                    "formula_obe": desc
                }

                steps.append({
                    "title": f"Eliminasi Baris {j+1}",
                    "desc": f"Membuat nol elemen di kolom {i+1}, baris {j+1}.",
                    "details": details,
                    "matrix": copy_mat(M),
                    "subst": None
                })
                
    x = [0.0] * n
    subst_steps = []
    
    # Nama variabel menyesuaikan n (3 -> x, y, z | 4 -> w, x, y, z)
    var_names = ["x", "y", "z"] if n == 3 else ["w", "x", "y", "z"] if n == 4 else [f"x{idx+1}" for idx in range(n)]

    for i in range(n-1, -1, -1):
        eq_parts = []
        for j in range(i+1, n):
            eq_parts.append(f"({_format_num(M[i][j])}) * ({_format_num(x[j])})")
        sum_str = " + ".join(eq_parts) if eq_parts else "0"
        
        sum_ax = sum(M[i][j] * x[j] for j in range(i+1, n))
        x[i] = (M[i][n] - sum_ax) / M[i][i]
        
        if abs(x[i]) < 1e-12: x[i] = 0.0
        
        formula = f"( {_format_num(M[i][n])} - ({sum_str}) ) / {_format_num(M[i][i])}"
        
        subst_steps.append({
            "idx": i,
            "var_name": var_names[i],
            "formula": formula,
            "val": _format_num(x[i])
        })
        
    steps.append({
        "title": "Substitusi Balik (Back Substitution)",
        "desc": "Mencari nilai variabel secara berurutan dari baris paling bawah ke atas.",
        "details": None,
        "matrix": None,
        "subst": subst_steps
    })
    
    return [_format_num(val) for val in x], steps


def gauss_jordan(A, b):
    n = len(b)
    M = []
    for i in range(n):
        M.append([float(val) for val in A[i]] + [float(b[i])])
    
    steps = []
    def copy_mat(mat):
        return [[_format_num(v) for v in row] for row in mat]
        
    steps.append({
        "title": "Matriks Augmented Awal [A|b]",
        "desc": "Bentuk awal SPL sebelum eliminasi Gauss-Jordan.",
        "matrix": copy_mat(M),
        "details": None
    })
    
    for i in range(n):
        # 1. Pivoting jika elemen pivot bernilai 0
        if abs(M[i][i]) < 1e-12:
            swapped = False
            for k in range(i+1, n):
                if abs(M[k][i]) > 1e-12:
                    M[i], M[k] = M[k], M[i]
                    steps.append({
                        "title": f"Pivoting Baris {i+1} dan {k+1}",
                        "desc": f"Tukar Baris {i+1} dengan Baris {k+1} karena elemen pivot bernilai 0.",
                        "matrix": copy_mat(M),
                        "details": None
                    })
                    swapped = True
                    break
            if not swapped:
                raise ValueError("SPL tidak memiliki solusi unik (Matriks Singular).")
                
        pivot_val = M[i][i]
        
        # 2. Normalisasi baris pivot agar elemen diagonal bernilai 1
        if abs(pivot_val - 1.0) > 1e-12:
            for k in range(i, n+1):
                M[i][k] /= pivot_val
            for k in range(n+1):
                if abs(M[i][k]) < 1e-12: M[i][k] = 0.0
                
            steps.append({
                "title": f"Normalisasi Pivot Baris {i+1}",
                "desc": f"Membagi seluruh elemen Baris {i+1} dengan {_format_num(pivot_val)} agar pivot a_{i+1}{i+1} = 1 (R{i+1} = R{i+1} / {_format_num(pivot_val)}).",
                "matrix": copy_mat(M),
                "details": {
                    "type": "normalization",
                    "row": i + 1,
                    "divisor": _format_num(pivot_val),
                    "formula": f"R{i+1} = R{i+1} / {_format_num(pivot_val)}"
                }
            })
            
        # 3. Eliminasi seluruh baris lain di atas dan di bawah pivot
        for j in range(n):
            if j != i and abs(M[j][i]) > 1e-12:
                target_val = M[j][i]
                factor = target_val # karena pivot baris i sudah 1
                
                for k in range(i, n+1):
                    M[j][k] -= factor * M[i][k]
                for k in range(n+1):
                    if abs(M[j][k]) < 1e-12: M[j][k] = 0.0
                    
                desc = f"R{j+1} = R{j+1} - ({_format_num(factor)}) * R{i+1}"
                if factor < 0:
                    desc = f"R{j+1} = R{j+1} + ({_format_num(abs(factor))}) * R{i+1}"
                    
                details = {
                    "type": "elimination",
                    "target_row": j + 1,
                    "target_col": i + 1,
                    "target_val": _format_num(target_val),
                    "pivot_row": i + 1,
                    "factor": _format_num(factor),
                    "formula_obe": desc
                }
                
                steps.append({
                    "title": f"Eliminasi Baris {j+1} (Kolom {i+1})",
                    "desc": f"Menghasilkan 0 pada elemen a_{j+1}{i+1} menggunakan pivot R{i+1}.",
                    "details": details,
                    "matrix": copy_mat(M)
                })
                
    solution = [_format_num(M[i][n]) for i in range(n)]
    return solution, steps


def check_and_pivot_diagonal_dominance(A, b, var_names=None):
    n = len(b)
    if var_names is None:
        var_names = ["x", "y", "z"] if n == 3 else [f"x{i+1}" for i in range(n)]
        
    def is_strictly_dominant(mat):
        for i in range(n):
            diag = abs(mat[i][i])
            off_diag = sum(abs(mat[i][j]) for j in range(n) if j != i)
            if diag <= off_diag:
                return False
        return True

    is_already_dominant = is_strictly_dominant(A)
    
    best_perm = None
    best_score = -float('inf')
    
    for perm in itertools.permutations(range(n)):
        perm_mat = [A[p] for p in perm]
        all_dom = True
        score = 0
        for i in range(n):
            diag = abs(perm_mat[i][i])
            off_diag = sum(abs(perm_mat[i][j]) for j in range(n) if j != i)
            if diag > off_diag:
                score += (diag - off_diag)
            else:
                all_dom = False
        if all_dom and score > best_score:
            best_score = score
            best_perm = perm

    # Jika tidak ada yang strictly dominant, pilih permutasi dengan diagonal terbesar
    if best_perm is None:
        for perm in itertools.permutations(range(n)):
            perm_mat = [A[p] for p in perm]
            score = sum(abs(perm_mat[i][i]) - sum(abs(perm_mat[i][j]) for j in range(n) if j != i) for i in range(n))
            if score > best_score:
                best_score = score
                best_perm = perm

    if best_perm is not None and best_perm != tuple(range(n)):
        new_A = [A[p] for p in best_perm]
        new_b = [b[p] for p in best_perm]
        pivoted = True
        explanation = [
            f"Baris {idx+1} mengambil Persamaan ({orig+1}) asal agar koefisien diagonal {var_names[idx]} dominan (nilai |{_format_num(new_A[idx][idx])}| > jumlah koefisien lainnya)."
            for idx, orig in enumerate(best_perm)
        ]
    else:
        new_A = [row[:] for row in A]
        new_b = b[:]
        pivoted = False
        explanation = ["Susunan persamaan sudah dominan diagonal secara optimal."]

    return new_A, new_b, pivoted, explanation, is_already_dominant


def generate_iteration_formulas(A, b, var_names, method="jacobi"):
    formulas = []
    n = len(b)
    for i in range(n):
        curr_var = var_names[i]
        b_val = _format_num(b[i])
        diag_val = _format_num(A[i][i])
        
        terms = []
        for j in range(n):
            if j == i: continue
            coeff = A[i][j]
            if abs(coeff) < 1e-12: continue
            
            other_var = var_names[j]
            k_tag = "(k+1)" if (method == "gauss_seidel" and j < i) else "(k)"
            
            sign = " - " if coeff > 0 else " + "
            abs_c = abs(coeff)
            c_str = "" if abs(abs_c - 1.0) < 1e-12 else f"{_format_num(abs_c)}*"
            terms.append(f"{sign}{c_str}{other_var}{k_tag}")
            
        rhs = f"{b_val}" + "".join(terms)
        formula = f"{curr_var}(k+1) = ({rhs}) / {diag_val}"
        formulas.append(formula)
    return formulas


def run_jacobi(A, b, var_names, tol=0.1, max_iter=100):
    n = len(b)
    x = [0.0] * n
    rows = []
    
    rows.append({
        "iteration": 0,
        "values": {var_names[i]: _format_num(x[i]) for i in range(n)},
        "errors": {var_names[i]: "-" for i in range(n)},
        "max_error": "-",
        "converged": False
    })
    
    for k in range(1, max_iter + 1):
        x_new = [0.0] * n
        for i in range(n):
            s = sum(A[i][j] * x[j] for j in range(n) if j != i)
            x_new[i] = (b[i] - s) / A[i][i]
            
        diffs = [abs(x_new[i] - x[i]) for i in range(n)]
        max_diff = max(diffs)
        converged = max_diff <= tol
        
        rows.append({
            "iteration": k,
            "values": {var_names[i]: _format_num(x_new[i]) for i in range(n)},
            "errors": {var_names[i]: _format_num(diffs[i]) for i in range(n)},
            "max_error": _format_num(max_diff),
            "converged": converged
        })
        
        x = x_new
        if converged:
            break
            
    solution = {var_names[i]: _format_num(x[i]) for i in range(n)}
    return solution, rows


def run_seidel(A, b, var_names, tol=0.1, max_iter=100):
    n = len(b)
    x = [0.0] * n
    rows = []
    
    rows.append({
        "iteration": 0,
        "values": {var_names[i]: _format_num(x[i]) for i in range(n)},
        "errors": {var_names[i]: "-" for i in range(n)},
        "max_error": "-",
        "converged": False
    })
    
    for k in range(1, max_iter + 1):
        x_prev = x[:]
        for i in range(n):
            s = sum(A[i][j] * x[j] for j in range(n) if j != i)
            x[i] = (b[i] - s) / A[i][i]
            
        diffs = [abs(x[i] - x_prev[i]) for i in range(n)]
        max_diff = max(diffs)
        converged = max_diff <= tol
        
        rows.append({
            "iteration": k,
            "values": {var_names[i]: _format_num(x[i]) for i in range(n)},
            "errors": {var_names[i]: _format_num(diffs[i]) for i in range(n)},
            "max_error": _format_num(max_diff),
            "converged": converged
        })
        
        if converged:
            break
            
    solution = {var_names[i]: _format_num(x[i]) for i in range(n)}
    return solution, rows

