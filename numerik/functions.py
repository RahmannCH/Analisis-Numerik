import math

def f1(x):
    return math.pow(2, x) - 2 - x ** 2

def f2(x):
    return math.pow(2.5, x) - 1.4 - 2.2 * x ** 2

def f3(x):
    return x ** 2 + math.exp(-2 * x) * math.sin(x)

def f3_derivative(x):
    return 2 * x - 2 * math.exp(-2 * x) * math.sin(x) + math.exp(-2 * x) * math.cos(x)

TUGAS = {
    "1": {
        "title": "Tugas 1",
        "description": "Penyelesaian akar menggunakan metode Bisection dan Regula Falsi.",
        "equations": [
            {
                "id": "persamaan1",
                "label": "Persamaan 1: f(x) = 2^x - 2 - x²",
                "function": f1,
                "default_xi": 4,
                "default_xu": 5,
            },
            {
                "id": "persamaan2",
                "label": "Persamaan 2: f(x) = 2.5^x - 1.4 - 2.2x²",
                "function": f2,
                "default_xi": 3,
                "default_xu": 5,
            }
        ],
        "default_tolerance": 0.5,
        "methods": [
            {"id": "bisection", "label": "Bisection"},
            {"id": "regula_falsi", "label": "Regula Falsi"}
        ]
    },
    "2": {
        "title": "Tugas 2",
        "description": "Penyelesaian akar pada range x=[0, 10] menggunakan metode Newton-Raphson dan Secant.",
        "equation_label": "f(x) = x² + e^{-2x}sin(x)",
        "function": f3,
        "derivative": f3_derivative,
        "default_x0": 1.0,
        "default_x1": 0.5,
        "default_tolerance": 0.5,
        "methods": [
            {"id": "newton_raphson", "label": "Newton-Raphson"},
            {"id": "secant", "label": "Secant"}
        ]
    },
    "3": {
        "title": "Tugas 3",
        "description": "Penyelesaian Sistem Persamaan Linier dengan Metode Eliminasi Gauss.",
        "equations": [
            {
                "id": "soal1",
                "label": "Soal 1 (SPL 3 Variabel: 2x-y+z=3 ...)",
                "matrix": [[2, -1, 1], [1, 3, -2], [3, -2, 4]],
                "vector": [3, 11, 1],
                "vars": ["x", "y", "z"]
            },
            {
                "id": "soal2",
                "label": "Soal 2 (SPL 4 Variabel: w+x+y+z=10 ...)",
                "matrix": [[1, 1, 1, 1], [2, 3, 1, 2], [1, 2, 2, 1], [3, 1, 3, 2]],
                "vector": [10, 18, 14, 20],
                "vars": ["w", "x", "y", "z"]
            }
        ]
    },
    "4": {
        "title": "Tugas 4",
        "description": "Penyelesaian SPL menggunakan Metode Eliminasi Gauss-Jordan, Iterasi Jacobi, dan Iterasi Gauss-Seidel.",
        "equations": [
            {
                "id": "latihan1",
                "label": "Latihan 1: (x - 2y + 5z = 12, x + 4y + 2z = 15, 5x + y - z = 4)",
                "matrix": [[1, -2, 5], [1, 4, 2], [5, 1, -1]],
                "vector": [12, 15, 4],
                "vars": ["x", "y", "z"],
                "default_tolerance": 0.1
            },
            {
                "id": "latihan2",
                "label": "Latihan 2: (x + 8y - 2z = -9, 10x - 3y + 6z = 24.5, -2x + 4y - 9z = -50)",
                "matrix": [[1, 8, -2], [10, -3, 6], [-2, 4, -9]],
                "vector": [-9, 24.5, -50],
                "vars": ["x", "y", "z"],
                "default_tolerance": 0.05
            }
        ],
        "methods": [
            {"id": "gauss_jordan", "label": "Eliminasi Gauss-Jordan"},
            {"id": "jacobi", "label": "Iterasi Jacobi"},
            {"id": "gauss_seidel", "label": "Iterasi Gauss-Seidel"}
        ]
    }
}
