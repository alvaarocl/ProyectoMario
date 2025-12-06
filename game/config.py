CONFIG_NIVELES = {
    # NIVEL 1: FÁCIL (Cada 3 repartos cura)
    1: {
        "cintas": 5, "vel_pares": 1.0, "vel_impares": 1.0, "cap_camion": 8,
        "int_jefe": 3, "fallos": 3,
        "pisos_mario": [224, 183, 142], "pisos_luigi": [224, 199, 158],
        "incremento_paquetes": 50,
        "repartos_para_vida": 3  # <--- NUEVO
    },

    # NIVEL 2: MEDIO (Cada 5 repartos cura)
    2: {
        "cintas": 7, "vel_pares": 1.0, "vel_impares": 1.5, "cap_camion": 20,
        "int_jefe": 5, "fallos": 3,
        "pisos_mario": [224, 183, 142, 101],
        "pisos_luigi": [224, 199, 158, 117],
        "incremento_paquetes": 30,
        "repartos_para_vida": 5  # <--- NUEVO
    },

    # NIVEL 3: EXTREMO (Cada 5 repartos cura)
    3: {
        "cintas": 9, "vel_pares": 1.5, "vel_impares": 2.0, "cap_camion": 30,
        "int_jefe": 5, "fallos": 3,
        "pisos_mario": [224, 183, 142, 101, 60],
        "pisos_luigi": [224, 199, 158, 117, 76],
        "incremento_paquetes": 30,
        "repartos_para_vida": 5  # <--- NUEVO
    },

    # NIVEL 4: CRAZY (NUNCA cura -> 0)
    4: {
        "cintas": 5, "vel_pares": -1, "vel_impares": -1, "cap_camion": 50,
        "int_jefe": 0, "fallos": 3,
        "pisos_mario": [224, 183, 142], "pisos_luigi": [224, 199, 158],
        "incremento_paquetes": 20,
        "repartos_para_vida": 0  # <--- 0 SIGNIFICA NUNCA
    }
}