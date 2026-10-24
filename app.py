from flask import Flask, render_template, request, redirect, url_for
from numerik.functions import TUGAS
from numerik.methods import (
    bisection, regula_falsi, newton_raphson, secant, gauss_elimination,
    gauss_jordan, check_and_pivot_diagonal_dominance, generate_iteration_formulas,
    run_jacobi, run_seidel, _format_num
)
import math

app = Flask(__name__)


@app.template_filter("number")
def number(value):
    return _format_num(value)


def generate_plot_data(func, x_min, x_max, points=200):
    """Menghasilkan array koordinat X dan Y untuk grafik Plotly dari Python."""
    step = (x_max - x_min) / points if points > 0 else 0
    x_vals = []
    y_vals = []
    
    # Beri margin sedikit agar grafik tidak mentok di ujung interval
    start_x = x_min - 1
    end_x = x_max + 1
    
    current_x = start_x
    for _ in range(points + 1):
        x_vals.append(round(current_x, 4))
        try:
            y_vals.append(round(func(current_x), 4))
        except (ValueError, OverflowError):
            y_vals.append(None)  # Jika terjadi error matematis pada koordinat tertentu
        current_x += step
        
    return {"x": x_vals, "y": y_vals}


@app.route("/")
def index():
    return render_template("index.html", tugas=TUGAS)


@app.route("/soal/1")
@app.route("/soal/2")
def redirect_soal12():
    return redirect(url_for("tugas1"))


@app.route("/soal/3")
def redirect_soal3():
    return redirect(url_for("tugas2"))


@app.route("/tugas/1", methods=["GET", "POST"])
def tugas1():
    config = TUGAS["1"]
    eq_options = {eq["id"]: eq for eq in config["equations"]}

    selected_eq_id = "persamaan1"
    selected_method = "bisection"
    xi = float(eq_options[selected_eq_id]["default_xi"])
    xu = float(eq_options[selected_eq_id]["default_xu"])
    tolerance = float(config["default_tolerance"])

    rows = None
    error_message = None
    plot_data = None

    if request.method == "POST":
        try:
            selected_eq_id = request.form.get("equation", "persamaan1")
            selected_method = request.form.get("method", "bisection")
            
            # Validasi form kosong
            if not request.form.get("xi") or not request.form.get("xu") or not request.form.get("tolerance"):
                raise ValueError("Harap lengkapi seluruh isian form.")
                
            xi = float(request.form.get("xi"))
            xu = float(request.form.get("xu"))
            tolerance = float(request.form.get("tolerance"))

            if selected_eq_id not in eq_options:
                raise ValueError("Persamaan tidak valid.")
            if xi >= xu:
                raise ValueError("Batas bawah (Xi) harus lebih kecil dari batas atas (Xu).")
            if tolerance <= 0:
                raise ValueError("Toleransi error harus lebih besar dari 0.")

            active_eq = eq_options[selected_eq_id]
            func = active_eq["function"]

            if selected_method == "bisection":
                rows = bisection(func, xi, xu, tolerance)
            elif selected_method == "regula_falsi":
                rows = regula_falsi(func, xi, xu, tolerance)
            else:
                raise ValueError("Metode tidak valid.")
                
            plot_data = generate_plot_data(func, xi, xu)

        except ValueError as err:
            # Pesan error yang ramah user
            error_message = str(err).replace("could not convert string to float", "Input harus berupa angka valid")
        except OverflowError:
            error_message = "Terjadi nilai matematis yang terlalu besar (Overflow). Coba perkecil rentang interval."

    return render_template(
        "tugas1.html",
        config=config,
        selected_eq_id=selected_eq_id,
        selected_method=selected_method,
        xi=xi,
        xu=xu,
        tolerance=tolerance,
        rows=rows,
        error_message=error_message,
        plot_data=plot_data
    )


@app.route("/tugas/2", methods=["GET", "POST"])
def tugas2():
    config = TUGAS["2"]

    selected_method = "newton_raphson"
    x0 = float(config["default_x0"])
    x1 = float(config["default_x1"])
    tolerance = float(config["default_tolerance"])

    rows = None
    error_message = None
    plot_data = None

    if request.method == "POST":
        try:
            selected_method = request.form.get("method", "newton_raphson")
            
            if not request.form.get("x0") or not request.form.get("tolerance"):
                 raise ValueError("Harap lengkapi isian form (Tebakan awal & Toleransi).")
                 
            x0 = float(request.form.get("x0"))
            x1 = float(request.form.get("x1")) if request.form.get("x1") else x1
            tolerance = float(request.form.get("tolerance"))

            if tolerance <= 0:
                raise ValueError("Toleransi error harus lebih besar dari 0.")

            func = config["function"]
            f_prime = config["derivative"]

            if selected_method == "newton_raphson":
                rows = newton_raphson(func, f_prime, x0, tolerance)
                # Ambil akar akhir untuk center plot
                akar_akhir = rows[-1]["xn1"] if rows else x0
            elif selected_method == "secant":
                rows = secant(func, x0, x1, tolerance)
                akar_akhir = rows[-1]["xr_plus_1"] if rows else x0
            else:
                raise ValueError("Metode tidak valid.")
                
            # Untuk Tugas 2 dosen minta plot range [0, 10], tapi kita set margin di generate_plot_data
            # Jadi kita kirim x_min=0, x_max=10
            plot_data = generate_plot_data(func, 0, 10, points=300)

        except ValueError as err:
            error_message = str(err).replace("could not convert string to float", "Input harus berupa angka valid")
        except OverflowError:
            error_message = "Terjadi nilai matematis yang terlalu besar (Overflow). Coba atur ulang tebakan awal."

    return render_template(
        "tugas2.html",
        config=config,
        selected_method=selected_method,
        x0=x0,
        x1=x1,
        tolerance=tolerance,
        rows=rows,
        error_message=error_message,
        plot_data=plot_data
    )

@app.route("/tugas/3", methods=["GET", "POST"])
def tugas3():
    config = TUGAS["3"]
    eq_options = {eq["id"]: eq for eq in config["equations"]}
    
    selected_eq_id = request.args.get("preset", "soal1")
    if selected_eq_id not in eq_options:
        selected_eq_id = "soal1"
        
    active_eq = eq_options[selected_eq_id]
    matrix = active_eq["matrix"]
    vector = active_eq["vector"]
    vars_names = active_eq["vars"]
    n = len(vector)
    
    solution = None
    steps = None
    error_message = None

    if request.method == "POST":
        try:
            # Baca matriks dari form jika ada
            n_post = int(request.form.get("n", n))
            A_post = []
            for i in range(n_post):
                row = []
                for j in range(n_post):
                    row.append(float(request.form.get(f"A_{i}_{j}", 0)))
                A_post.append(row)
            b_post = [float(request.form.get(f"b_{i}", 0)) for i in range(n_post)]
            
            # Jika user memilih preset dari dropdown form
            if request.form.get("equation") and request.form.get("equation") != selected_eq_id:
                return redirect(url_for("tugas3", preset=request.form.get("equation")))

            matrix = A_post
            vector = b_post
            n = n_post
            vars_names = ["w", "x", "y", "z"] if n == 4 else ["x", "y", "z"]

            solution, steps = gauss_elimination(matrix, vector)
            
        except ValueError as err:
            error_message = str(err).replace("could not convert string to float", "Input harus berupa angka valid")
        except ZeroDivisionError:
             error_message = "Terjadi pembagian dengan nol (SPL tidak memiliki solusi unik)."
        except OverflowError:
            error_message = "Terjadi nilai matematis yang terlalu besar (Overflow)."

    return render_template(
        "tugas3.html",
        config=config,
        selected_eq_id=selected_eq_id,
        n=n,
        matrix=matrix,
        vector=vector,
        vars_names=vars_names,
        solution=solution,
        steps=steps,
        error_message=error_message
    )

@app.route("/tugas/4", methods=["GET", "POST"])
def tugas4():
    config = TUGAS["4"]
    eq_options = {eq["id"]: eq for eq in config["equations"]}
    
    selected_eq_id = request.args.get("preset", "latihan1")
    if selected_eq_id not in eq_options:
        selected_eq_id = "latihan1"
        
    active_eq = eq_options[selected_eq_id]
    matrix = active_eq["matrix"]
    vector = active_eq["vector"]
    vars_names = active_eq["vars"]
    n = len(vector)
    tolerance = float(active_eq.get("default_tolerance", 0.1))
    selected_method = request.args.get("method", "gauss_jordan")
    
    solution = None
    steps = None
    rows = None
    pivoting_info = None
    formulas = None
    error_message = None

    if request.method == "POST":
        try:
            if request.form.get("equation") and request.form.get("equation") != selected_eq_id:
                return redirect(url_for("tugas4", preset=request.form.get("equation"), method=request.form.get("method", "gauss_jordan")))
                
            selected_method = request.form.get("method", "gauss_jordan")
            tolerance = float(request.form.get("tolerance", tolerance))
            
            n_post = int(request.form.get("n", n))
            A_post = []
            for i in range(n_post):
                row = []
                for j in range(n_post):
                    row.append(float(request.form.get(f"A_{i}_{j}", "0")))
                A_post.append(row)
            b_post = [float(request.form.get(f"b_{i}", "0")) for i in range(n_post)]
            
            matrix = A_post
            vector = b_post
            n = n_post
            vars_names = ["x", "y", "z"] if n == 3 else [f"x{i+1}" for i in range(n)]

            if selected_method == "gauss_jordan":
                solution, steps = gauss_jordan(matrix, vector)
            elif selected_method in ("jacobi", "gauss_seidel"):
                piv_A, piv_b, was_pivoted, explanations, already_dom = check_and_pivot_diagonal_dominance(matrix, vector, vars_names)
                pivoting_info = {
                    "was_pivoted": was_pivoted,
                    "explanations": explanations,
                    "already_dom": already_dom,
                    "original_A": matrix,
                    "original_b": vector,
                    "pivoted_A": piv_A,
                    "pivoted_b": piv_b
                }
                
                formulas = generate_iteration_formulas(piv_A, piv_b, vars_names, method=selected_method)
                
                if selected_method == "jacobi":
                    solution, rows = run_jacobi(piv_A, piv_b, vars_names, tol=tolerance)
                else:
                    solution, rows = run_seidel(piv_A, piv_b, vars_names, tol=tolerance)
            else:
                raise ValueError("Metode tidak valid.")

        except ValueError as err:
            error_message = str(err).replace("could not convert string to float", "Input harus berupa angka valid")
        except ZeroDivisionError:
            error_message = "Terjadi pembagian dengan nol pada saat perhitungan."
        except OverflowError:
            error_message = "Terjadi nilai matematis yang terlalu besar (Overflow)."

    return render_template(
        "tugas4.html",
        config=config,
        selected_eq_id=selected_eq_id,
        selected_method=selected_method,
        n=n,
        matrix=matrix,
        vector=vector,
        vars_names=vars_names,
        tolerance=tolerance,
        solution=solution,
        steps=steps,
        rows=rows,
        pivoting_info=pivoting_info,
        formulas=formulas,
        error_message=error_message
    )

if __name__ == "__main__":
    app.run(debug=True)
