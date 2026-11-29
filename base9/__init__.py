"""
Motor Matemático Base 9 - Sistema Helicoidal
=============================================
Implementación completa del canon NSils.

Versión: 2.0.0
Autor: J. Inostroza P.

Módulos integrados:
- Fase 1: Núcleo
- Fase 2: Lógica, geometría, cálculo, frecuencia, visualización
- Fase 3: Álgebra lineal, física, dualidad, visualización 3D
- Fase 4: Audio, exportación
- Fase 6: Estadística
- Fase 7: Topología, ecuaciones diferenciales, optimización, series
- Fase 8: Álgebra abstracta, geometría diferencial, grafos, probabilidad
- Fase 9: Teoría de números, categorías, análisis complejo,
          información, machine learning, criptografía
- Fase 10: Ecuaciones parciales, señales, electromagnetismo,
           mecánica cuántica, algoritmos, fluidos
- Fase 11: Relatividad, cosmología, termodinámica,
           control automático, química, biología
- Fase 12: Geometría algebraica, teoría de medida, análisis funcional,
           teoría de nudos, teoría de representaciones,
           computación cuántica, teoría de pruebas
"""

# ============================================================
# FASE 1 — NÚCLEO
# ============================================================

from .constantes import (
    PHI9, PI9, T9, E9, N09,
    F0, CS9, C9, U9, THETA9,
    NOMBRES,
)
from .numero import H9
from .operaciones import multiplicar, sumar, restar, dividir
from .conversion import (
    a_base9, a_base10,
    formatear_base9, formatear_base10,
)
from .trigonometria import (
    sin9, cos9, tan9,
    identidad_pitagorica,
)

# ============================================================
# FASE 2 — LÓGICA, GEOMETRÍA, CÁLCULO, FRECUENCIA, VISUALIZACIÓN
# ============================================================

from .logica import (
    V9,
    neg9, and9, or9, imp9, iff9,
    es_verdadero, tabla_verdad,
)
from .geometria import (
    espiral_logaritmica,
    circunferencia_helicoidal,
    recta_helicoidal,
    poligono_helicoidal,
    distancia_helicoidal_cuadrado,
    cuadratura_circulo,
    triseccion_angulo,
    duplicacion_cubo,
    pitagoras_helicoidal_cuadrado,
    suma_angulos_triangulo,
    area_circulo_helicoidal,
    ecuacion_maestra,
)
from .calculo import (
    derivada_helicoidal,
    integral_helicoidal,
    derivada_phi9x,
    derivada_sin9,
    derivada_cos9,
    derivada_xn,
    integral_xn,
    integral_phi9x,
    integral_sin9,
    integral_cos9,
    regla_cadena_helicoidal,
    teorema_fundamental_calculo,
    ecuacion_diferencial_basica,
    factor_radial,
    factor_angular,
    CERO9,
    E9_CALC,
    FACTOR_TRIG,
    PASO_9,
    H_9,
)
from .frecuencia import (
    NOTAS,
    A_SECUENCIA,
    F_CLOCK_9,
    FS_9,
    N_OCTAVAS,
    N_NOTAS,
    frecuencia_canonica,
    frecuencia_mi,
    frecuencia_desde_nota,
    notas_de_octava,
    octava_de_frecuencia,
    frecuencia_desplazada,
    rango_desplazado,
    matriz_completa,
    matriz_completa_float,
    mostrar_matriz,
    mostrar_matriz_exacta,
    verificar_matriz_canonica,
)
from .visualizacion import (
    graficar_espiral,
    graficar_poligono,
    graficar_matriz_frecuencial,
    graficar_sin9_cos9,
)

# ============================================================
# FASE 3 — ÁLGEBRA LINEAL, FÍSICA, DUALIDAD, VISUALIZACIÓN 3D
# ============================================================

from .algebra_lineal import (
    vector_helicoidal,
    norma_helicoidal_cuadrado,
    producto_interno_helicoidal,
    son_ortogonales,
    matriz_helicoidal,
    matriz_identidad_helicoidal,
    suma_matrices_helicoidal,
    producto_matrices_helicoidal,
    determinante_helicoidal,
    inversa_helicoidal,
    traspuesta_helicoidal,
    matriz_rotacion_helicoidal,
)
from .fisica import (
    onda_helicoidal,
    longitud_onda_helicoidal,
    periodo_helicoidal,
    frecuencia_angular,
    onda_2d,
    frecuencia_fundamental,
    velocidad_sonido,
    impedancia_acustica,
    intensidad_acustica,
    nivel_intensidad,
    frecuencias_octava,
    energia_cinetica,
    energia_potencial,
    energia_total,
    fuerza_newton_helicoidal,
    momentum_lineal,
    constantes_fisicas,
)
from .dualidad import (
    radio_plano,
    radio_esferico,
    generar_espiral_plana,
    generar_espiral_esferica,
    verificar_invariancia,
    distancia_helicoidal,
)
from .visualizacion3d import (
    grafico_espiral_3d,
    grafico_espiral_plana,
    grafico_matriz_frecuencial_3d,
    grafico_onda_3d,
)

# ============================================================
# FASE 4 — AUDIO Y EXPORTACIÓN
# ============================================================

from .audio import (
    generar_tono,
    reproducir_tono,
    reproducir_nota,
    reproducir_octava,
    guardar_wav,
)
from .exportacion import (
    exportar_csv,
    exportar_matriz_frecuencial,
    exportar_constantes,
    exportar_pdf_matriz,
)

# ============================================================
# FASE 6 — ESTADÍSTICA
# ============================================================

from .estadistica import (
    media_helicoidal,
    mediana_helicoidal,
    moda_helicoidal,
    varianza_helicoidal,
    desviacion_estandar_helicoidal,
    rango_helicoidal,
    coeficiente_variacion_helicoidal,
    covarianza_helicoidal,
    correlacion_helicoidal,
    distribucion_uniforme_helicoidal,
    distribucion_normal_helicoidal,
    frecuencia_observada,
    frecuencia_relativa,
    momento_helicoidal,
    asimetria_helicoidal,
    curtosis_helicoidal,
    resumen_estadistico,
)

# ============================================================
# FASE 7 — TOPOLOGÍA, ECUACIONES DIFERENCIALES, OPTIMIZACIÓN, SERIES
# ============================================================

from .topologia import (
    EspacioTopologicoHelicoidal,
    distancia_topologica_cuadrado,
    distancia_helicoidal_pura_cuadrado,
    bola_abierta,
    funcion_continua_helicoidal,
    es_abierto_helicoidal,
    es_cerrado_helicoidal,
    clausura_helicoidal,
    interior_helicoidal,
    frontera_helicoidal,
    es_compacto_helicoidal,
    es_conexo_helicoidal,
    grupo_fundamental_circulo,
    grupo_fundamental_esfera,
    puntos_espiral_topologica,
    constantes_topologia,
)
from .ecuaciones_diferenciales import (
    euler_helicoidal,
    runge_kutta_4_helicoidal,
    oscilador_helicoidal_edo,
    oscilador_radial_edo,
    oscilador_radial_inverso_edo,
    oscilador_angular_edo,
    ecuacion_onda_helicoidal,
    sistema_lineal_helicoidal,
    ecuacion_diferencial_basica,
    factor_radial,
    factor_angular,
    PASO_9,
    H_9,
)
from .oscilador_helicoidal import (
    oscilador_radial,
    oscilador_radial_inverso,
    oscilador_angular,
    oscilador_helicoidal,
    periodo_helicoidal,
    frecuencia_helicoidal,
    energia_radial,
    PERIODO_ANGULAR_9,
    PASO_ANGULAR_9,
    N_PASOS_POR_CICLO,
    OMEGA_9,
)
from .optimizacion import (
    descenso_gradiente_helicoidal,
    gradiente_numerico_helicoidal,
    newton_helicoidal,
    biseccion_helicoidal,
    multiplicadores_lagrange_helicoidal,
    busqueda_lineal_helicoidal,
)
from .series import (
    fibonacci_helicoidal,
    fibonacci_helicoidal_binet,
    fibonacci_helicoidal_inversa,
    sucesion_geometrica_helicoidal,
    sucesion_aritmetica_helicoidal,
    suma_geometrica_helicoidal,
    suma_armonica_helicoidal,
    serie_exponencial_helicoidal,
    serie_seno_helicoidal,
    serie_coseno_helicoidal,
    coeficientes_fourier_helicoidales,
    reconstruir_fourier_helicoidal,
    serie_converge,
    razon_convergencia,
)

# ============================================================
# FASE 8 — ÁLGEBRA ABSTRACTA, GEOMETRÍA DIFERENCIAL, GRAFOS, PROBABILIDAD
# ============================================================

from .algebra_abstracta import (
    GrupoHelicoidal,
    GrupoAbelianoHelicoidal,
    AnilloHelicoidal,
    homomorfismo_grupos,
    isomorfismo_grupos,
    grupo_ciclico_helicoidal,
    grupo_multiplicativo_helicoidal,
    orden_elemento_helicoidal,
)
from .geometria_diferencial import (
    curva_espiral,
    derivada_numerica,
    tangente_curva,
    tangente_curva_cuadrado,
    producto_vectorial_3d,
    producto_punto_3d,
    norma_cuadrado_3d,
    curvatura_cuadrado,
    torsion_cuadrado,
    superficie_helicoidal,
    metrica_helicoidal,
    longitud_arco_cuadrado,
)
from .grafos import (
    GrafoHelicoidal,
    bfs_helicoidal,
    dfs_helicoidal,
    camino_mas_corto,
    es_arbol,
    colorear_helicoidal,
    numero_cromatico_aproximado,
    grafo_ciclo_helicoidal,
    grafo_completo_helicoidal,
    grafo_espiral_helicoidal,
)
from .probabilidad import (
    EspacioProbabilidadHelicoidal,
    probabilidad_condicional,
    teorema_bayes,
    son_independientes,
    uniforme_helicoidal,
    normal_helicoidal,
    binomial_helicoidal,
    poisson_helicoidal,
    exponencial_helicoidal,
    esperanza_discreta,
    varianza_discreta,
    desviacion_estandar,
    cadena_markov_helicoidal,
    camino_aleatorio_helicoidal,
    simulacion_monte_carlo_helicoidal,
)

# ============================================================
# FASE 9 — TEORÍA DE NÚMEROS, CATEGORÍAS, ANÁLISIS COMPLEJO,
#          INFORMACIÓN, MACHINE LEARNING, CRIPTOGRAFÍA
# ============================================================

from .teoria_numeros import (
    es_primo,
    criba_eratostenes,
    primos_gemelos,
    factorizar,
    mcd,
    mcm,
    phi_euler,
    tau_divisores,
    sigma_divisores,
    mod_inverso,
    teorema_chino_restos,
    diofantina_lineal,
)
from .teoria_categorias import (
    CategoriaHelicoidal,
    FunctorHelicoidal,
    TransformacionNaturalHelicoidal,
    categoria_conjuntos,
    categoria_grupos_helicoidal,
    functor_identidad,
    producto_categorico,
    coproducto_categorico,
    limite_categorico,
    colimite_categorico,
)
from .analisis_complejo import (
    E9_AC,
    suma_compleja,
    resta_compleja,
    producto_complejo,
    division_compleja,
    modulo_complejo_cuadrado,
    conjugado_complejo,
    argumento_reticula,
    forma_polar_cuadrado,
    derivada_compleja,
    es_holomorfa,
    integral_contorno_circulo,
    exp_complejo,
    log_complejo,
    euler_formula,
    residuo,
    teorema_residuos,
    constantes_analisis_complejo,
)
from .teoria_informacion import (
    entropia_shannon,
    entropia_helicoidal,
    entropia_datos,
    informacion_mutua,
    codigo_huffman,
    longitud_media_codigo,
    capacidad_canal_shannon,
    capacidad_canal_helicoidal,
    razon_compresion,
    redundancia,
    divergencia_kl,
    entropia_cruzada,
)
from .machine_learning import (
    regresion_lineal_helicoidal,
    predecir_lineal,
    sigmoide,
    regresion_logistica_helicoidal,
    predecir_logistica,
    RedNeuronalHelicoidal,
    k_means_helicoidal,
    mse,
    precision,
    matriz_confusion,
)
from .criptografia import (
    generar_claves_rsa,
    cifrar_rsa,
    descifrar_rsa,
    diffie_hellman,
    hash_sha256,
    hash_sha512,
    hash_md5,
    cifrado_cesar,
    descifrar_cesar,
    cifrado_xor,
    suma_puntos_curva_eliptica,
    multiplicacion_escalar_curva,
    cifrado_vigenere,
    descifrar_vigenere,
)

# ============================================================
# FASE 10 — ECUACIONES PARCIALES, SEÑALES, ELECTROMAGNETISMO,
#           MECÁNICA CUÁNTICA, ALGORITMOS, FLUIDOS
# ============================================================

from .ecuaciones_parciales import (
    ecuacion_calor_1d,
    ecuacion_onda_1d,
    ecuacion_laplace_2d,
    ecuacion_schrodinger_1d,
    elementos_finitos_1d,
)
from .procesamiento_senales import (
    dft_helicoidal,
    fft_helicoidal,
    ifft_helicoidal,
    espectro_potencia,
    filtro_pasa_bajos,
    filtro_pasa_altos,
    filtro_pasa_banda,
    convolucion_helicoidal,
    correlacion_cruzada,
    autocorrelacion,
    ventana_hamming,
    ventana_hann,
    ventana_blackman,
    ventana_helicoidal,
    espectrograma,
    wavelet_haar,
    frecuencia_dominante,
    snr,
)
from .electromagnetismo import (
    constantes_em,
    fuerza_coulomb,
    campo_electrico,
    potencial_electrico,
    ley_gauss_flujo,
    campo_magnetico_hilo,
    campo_magnetico_solenoide,
    fem_inducida,
    onda_em_1d,
    campo_magnetico_onda,
    vector_poynting_canonico,
    intensidad_onda_em,
    maxwell_gauss,
    maxwell_gauss_magnetico,
    maxwell_faraday,
    maxwell_ampere,
    ley_ohm,
    ley_kirchhoff_corriente,
    ley_kirchhoff_voltaje,
    impedancia_rc,
    impedancia_rl,
    impedancia_rlc,
    resonancia_lc_cuadrado,
    potencia_electrica,
    ley_snell,
    coeficiente_reflexion,
    coeficiente_transmision,
)
from .mecanica_cuantica import (
    HBAR_9,
    ALPHA_9,
    E9_Q,
    NORMALIZACION_9,
    NIVELES_CANON,
    qubit,
    qubit_0,
    qubit_1,
    qubit_2,
    qubit_mas,
    qubit_menos,
    estado_bell,
    estado_bell_psi_menos,
    operador_posicion,
    operador_momento,
    operador_pauli_x,
    operador_pauli_z,
    conmutador,
    puerta_x,
    puerta_z,
    puerta_h,
    producto_matrices,
    producto_tensor,
    niveles_energia_hidrogeno,
    transicion_energia,
    frecuencia_transicion,
    incertidumbre_heisenberg,
    espin_1_2,
    rotar_espin,
    es_entrelazado,
    fidelidad,
    schrodinger_1d_estado,
    densidad_probabilidad,
)
from .algoritmos import (
    bubble_sort,
    merge_sort,
    quick_sort,
    ordenamiento_helicoidal,
    busqueda_lineal,
    busqueda_binaria,
    busqueda_binaria_helicoidal,
    fibonacci_dp,
    mochila_01,
    subsecuencia_comun_mas_larga,
    dijkstra,
    prim_mst,
    distancia_levenshtein,
    kmp_busqueda,
)
from .dinamica_fluidos import (
    numero_reynolds,
    regimen_flujo,
    numero_mach,
    regimen_mach,
    presion_bernoulli,
    caudal,
    ecuacion_continuidad,
    ley_poiseuille,
    ley_stokes,
    velocidad_terminal,
    velocidad_onda_gravedad,
    velocidad_onda_capilar,
    velocidad_sound_fluido,
    velocidad_sonido_base9,
    navier_stokes_1d,
    ecuacion_continuidad_fluido,
    flujo_potencial_uniforme,
    flujo_potencial_fuente,
    flujo_potencial_vortice,
    espesor_capa_limite,
    coeficiente_friccion,
)

# ============================================================
# FASE 11 — RELATIVIDAD, COSMOLOGÍA, TERMODINÁMICA,
#           CONTROL, QUÍMICA, BIOLOGÍA
# ============================================================

from .relatividad import (
    C_9,
    G_9,
    HBAR_9,
    ALPHA_9,
    gamma_cuadrado,
    gamma_lorentz_helicoidal_cuadrado,
    contraccion_longitud_cuadrado,
    contraccion_volumen_cuadrado,
    dilatacion_tiempo_cuadrado,
    transformacion_lorentz,
    composicion_velocidades,
    intervalo_espaciotiempo_cuadrado,
    masa_relativista_cuadrado,
    momento_relativista_cuadrado,
    energia_total_cuadrado,
    energia_reposo,
    energia_reposo_cuadrado,
    energia_momento_cuadrado,
    energia_umbral,
    tiempo_propio_cuadrado,
    paradoja_gemelos_cuadrado,
    doppler_relativista_cuadrado,
    radio_schwarzschild,
    tiempo_gravitacional_cuadrado,
    curvatura_escalar_traza,
    velocidad_limite,
    constantes_relatividad,
)
from .cosmologia import (
    H0_9,
    G_9,
    C_9,
    T_CMB_9,
    OMEGA_MATERIA,
    OMEGA_RADIACION,
    OMEGA_VACIO,
    OMEGA_TOTAL,
    N_ESPECTRAL,
    X_HIDROGENO,
    Y_HELIO,
    constante_hubble,
    densidad_critica,
    parametro_densidad,
    parametro_densidad_materia,
    parametro_densidad_radiacion,
    parametro_densidad_vacio,
    densidad_total,
    ecuacion_friedmann,
    factor_escala,
    factor_escala_vacio,
    factor_escala_materia_cuadrado,
    factor_escala_radiacion_cuadrado,
    edad_universo,
    redshift,
    factor_escala_desde_z,
    velocidad_recesion,
    temperatura_cmb,
    temperatura_universo,
    abundancia_hidrogeno,
    abundancia_helio,
    densidad_materia_oscura,
    densidad_energia_oscura,
    densidad_energia_9,
    escalado_densidad,
    funcion_correlacion,
    espectro_potencia,
    horizonte_particula,
    horizonte_evento,
    distancia_comovil,
    tiempo_conformacional,
    constantes_cosmologicas,
)
from .termodinamica import (
    R_9,
    K_B_9,
    SIGMA_9,
    CERO_9,
    T_REF_9,
    log9_exacto,
    primera_ley,
    segunda_ley_entropia,
    tercera_ley,
    ley_cero,
    ley_cero_helicoidal,
    ecuacion_gases_ideales,
    energia_interna_gas_ideal,
    entalpia,
    proceso_isotermo,
    proceso_adiabatico,
    proceso_isocoro,
    proceso_isobaro,
    proceso_politropico,
    trabajo_isotermo,
    entropia_boltzmann,
    entropia_cambio_gas,
    entropia_mezcla,
    ciclo_carnot,
    trabajo_carnot,
    cop_refrigerador,
    cop_bomba_calor,
    conduccion_calor,
    conveccion_calor,
    radiacion_stefan_boltzmann,
    ley_newton_enfriamiento,
    energia_libre_helmholtz,
    energia_libre_gibbs,
    entalpia_libre,
    potencial_gran_canonico,
    constantes_termodinamicas,
)
from .control_automatico import (
    E9_CTRL,
    T_ESTAB_9,
    TOL_9_CTRL,
    transformada_laplace,
    laplace_escalon,
    laplace_exponencial,
    laplace_seno,
    laplace_coseno,
    laplace_retardo,
    SistemaControl,
    sistema_primer_orden,
    sistema_segundo_orden,
    sistema_integrador,
    sistema_retardo,
    frecuencia_natural_9,
    PID,
    criterio_routh_hurwitz,
    margen_ganancia,
    estabilidad_helicoidal,
    respuesta_escalon,
    tiempo_establecimiento,
    sobreimpulso,
    error_estado_estacionario,
    constantes_control,
)
from .quimica import (
    R_9,
    K_B_9,
    N_A_9,
    E_9_Q,
    E_ION_H_9,
    NIVELES_CANON,
    PH_NEUTRO_9,
    numero_atomico_helicoidal,
    niveles_energia_atomico,
    configuracion_electronica,
    energia_enlace_coulomb_cuadrado,
    energia_enlace_covalente_cuadrado,
    longitud_enlace,
    angulo_enlace_helicoidal,
    velocidad_reaccion,
    ecuacion_arrhenius,
    equilibrio_kc,
    constante_equilibrio_gibbs,
    ley_henry,
    ley_raoult,
    entalpia_reaccion,
    entropia_reaccion,
    energia_libre_gibbs,
    espontaneidad,
    ph_desde_concentracion,
    poh_desde_concentracion,
    ph_desde_poh,
    constante_acidez_desde_Ka,
    buffer_hasselbalch,
    ph_neutro,
    vida_media_primer_orden,
    vida_media_segundo_orden,
    constantes_quimicas,
)
from .biologia import (
    F_CARDIACA_9,
    F_RESPIRATORIA_9,
    C_S9_TEJIDO,
    F_ADN_9,
    E9_BIO,
    estructura_adn,
    apareamiento_bases,
    complementario,
    transcripcion,
    traduccion_codones,
    energia_plegamiento,
    ecuacion_michaelis_menten,
    frecuencia_resonancia_proteina,
    frecuencia_alelica,
    ecuacion_crecimiento_logistico,
    tiempo_duplicacion_poblacion,
    ecuacion_gompertz,
    frecuencia_cardiaca_base9,
    frecuencia_respiratoria_base9,
    frecuencia_cardiaca_octava,
    ritmo_circadiano,
    fotosintesis,
    respiracion_celular,
    eficiencia_energetica,
    potencial_membrana,
    ecuacion_hodgkin_huxley,
    potencial_accion,
    velocidad_sonido_tejido,
    velocidad_sonido_agua,
    velocidad_sonido_hueso,
    impedancia_acustica_tejido,
    constantes_biologicas,
)

# ============================================================
# FASE 12 — GEOMETRÍA ALGEBRAICA, TEORÍA DE MEDIDA, ANÁLISIS FUNCIONAL,
#           TEORÍA DE NUDOS, TEORÍA DE REPRESENTACIONES,
#           COMPUTACIÓN CUÁNTICA, TEORÍA DE PRUEBAS
# ============================================================

from .geometria_algebraica import (
    polinomio_homogeneo,
    evaluar_polinomio,
    variedad_afin,
    anillo_polinomios,
    curva_eliptica_cuadrado,
    curva_fermat,
    parabola_helicoidal,
    hiperbola_helicoidal_cuadrado,
    ideal_generado,
    base_grobner_simple,
    division_polinomios,
    punto_proyectivo,
    recta_proyectiva,
    interseccion_rectas,
    plano_proyectivo,
    superficie_cuadrica,
    superficie_helicoidal_algebraica,
    dimension_variedad,
    grado_curva,
)
from .teoria_medida import (
    SigmaAlgebra,
    Medida,
    medida_lebesgue_intervalo,
    medida_dirac,
    medida_contadora,
    integral_lebesgue,
    integral_simple,
    es_medible_cero,
    casi_todas_partes,
    convergencia_casi_segura,
    convergencia_en_medida,
    teorema_convergencia_monotona,
    teorema_convergencia_dominada,
)
from .analisis_funcional import (
    EspacioBanach,
    EspacioHilbert,
    OperadorLineal,
    operador_identidad,
    operador_adjunto,
    operador_autoadjunto,
    operador_unitario,
    espectro_operador,
    radio_espectral,
    resolvente,
    teorema_hahn_banach,
    teorema_aplicacion_abierta,
    teorema_grafico_cerrado,
    norma_lp,
    norma_l_infinito,
    espacio_lp,
    base_ortogonal,
    proyeccion_ortogonal,
)
from .teoria_knots import (
    nudo_trivial,
    nudo_trefoil,
    nudo_figura_ocho,
    nudo_cinco,
    polinomio_alexander,
    polinomio_jones,
    polinomio_homfly,
    numero_cruces,
    genero_nudo,
    es_nudo_alternante,
    es_nudo_prime,
    suma_conectada,
    reflexion_nudo,
    inversion_nudo,
    enlace_hopf,
    enlace_borromeo,
    numero_enlazamiento,
    grupo_fundamental_nudo,
    parametrizacion_trefoil,
    parametrizacion_figura_ocho,
)
from .teoria_representaciones import (
    Representacion,
    representacion_trivial,
    representacion_regular,
    representacion_z2,
    representacion_z3,
    caracter,
    tabla_caracteres,
    es_irreducible,
    descomposicion_irreducible,
    su2_generadores,
    conmutador_lie,
    verificar_algebra_lie,
    representacion_su2,
    espin_operadores,
    teorema_peter_weyl,
)
from .computacion_cuantica import (
    qubit,
    qubit_0,
    qubit_1,
    qubit_mas,
    qubit_menos,
    medir_qubit,
    puerta_x,
    puerta_y,
    puerta_z,
    puerta_h,
    puerta_s,
    puerta_t,
    puerta_rotacion_y,
    puerta_cnot,
    puerta_cz,
    producto_tensor,
    estado_bell,
    estado_bell_psi_menos,
    medir_2qubits,
    algoritmo_deutsch,
    algoritmo_teleportacion,
    algoritmo_grover,
    algoritmo_shor,
    qft,
    entropia_von_neumann,
    es_entrelazado,
    fidelidad,
)
from .teoria_pruebas import (
    Secuente,
    regla_axioma,
    regla_corte,
    regla_introduccion_conjuncion,
    regla_eliminacion_conjuncion,
    regla_introduccion_disyuncion,
    regla_eliminacion_disyuncion,
    regla_introduccion_implicacion,
    regla_eliminacion_implicacion,
    Tipo,
    TipoFuncion,
    TipoProducto,
    TipoSuma,
    curry_howard,
    termino_identidad,
    termino_composicion,
    termino_aplicacion,
    verificar_prueba,
    prueba_valida,
    teorema_deduccion,
    teorema_completitud,
    teorema_incompletitud,
    teorema_corte_eliminacion,
)

# ============================================================
# FASE 13 — ECONOMÍA, FINANZAS, LINGÜÍSTICA, PSICOLOGÍA,
#           RESISTENCIA DE MATERIALES, ELECTRÓNICA,
#           TELECOMUNICACIONES, ENERGÍA
# ============================================================

from .economia import (
    demanda_lineal,
    oferta_lineal,
    equilibrio_mercado,
    elasticidad_precio,
    excedente_consumidor,
    excedente_productor,
    pib,
    deflactor_pib,
    inflacion,
    tasa_desempleo,
    multiplicador_keynesiano,
    curva_phillips,
    utilidad_cobb_douglas,
    costo_total,
    costo_medio,
    costo_marginal,
    beneficio,
    punto_equilibrio_empresa,
    modelo_solow,
    estado_estacionario,
    funcion_produccion_cobb_douglas,
    ecuacion_fisher,
    valor_presente_neto,
    tasa_interna_retorno,
)
from .finanzas import (
    interes_simple,
    interes_compuesto,
    interes_continuo,
    tasa_efectiva_anual,
    valor_presente,
    valor_futuro,
    anualidad_pago,
    rendimiento_esperado,
    varianza_portafolio,
    desviacion_portafolio,
    sharpe_ratio,
    beta_activo,
    capm,
    black_scholes_call,
    black_scholes_put,
    paridad_call_put,
    delta_call,
    valor_en_riesgo,
    var_historico,
    maximo_drawdown,
    valoracion_dividendos,
    valoracion_flujos_libres,
    precio_beneficio,
)
from .linguistica import (
    contar_silabas,
    contar_fonemas,
    es_aguda,
    plural_es,
    genero_es,
    analizar_morfologia,
    analizar_oracion,
    es_pregunta,
    es_exclamacion,
    similitud_jaccard,
    frecuencia_palabras,
    palabras_mas_frecuentes,
    longitud_media_palabras,
    indice_legibilidad,
    diversidad_lexica,
    entropia_texto,
    alfabeto_morse,
    texto_a_morse,
)
from .psicologia import (
    condicionamiento_clasico,
    condicionamiento_operante,
    curva_aprendizaje,
    ley_practica,
    olvido_ebbinghaus,
    capacidad_memoria_corto_plazo,
    chunking,
    curva_posicion_serial,
    tiempo_reaccion_ley_hick,
    ley_stevens,
    ley_weber_fechner,
    umbral_diferencial,
    modelo_rescorla_wagner,
    utilidad_esperada,
    aversion_riesgo,
    teoria_prospectos,
    modelo_circumplejo,
    intensidad_emocional,
    big_five,
    mbti,
)
from .resistencia_materiales import (
    esfuerzo,
    deformacion,
    ley_hooke,
    modulo_young,
    modulo_poisson,
    modulo_corte,
    momento_flector_carga_puntual,
    deflexion_max_carga_puntual,
    deflexion_max_carga_distribuida,
    esfuerzo_flexion,
    esfuerzo_torsion,
    angulo_torsion,
    momento_polar_inercia_circulo,
    momento_inercia_rectangulo,
    carga_critica_euler,
    esbeltez,
    ley_basquin,
    ley_coffin_manson,
    vida_fatiga,
    factor_intensidad_esfuerzo,
    tenacidad_fractura,
)
from .electronica import (
    E9_ELEC,
    V_T_9,
    I_S_9,
    ley_ohm,
    potencia_electrica,
    resistencias_serie,
    resistencias_paralelo,
    capacitores_serie,
    capacitores_paralelo,
    inductores_serie,
    inductores_paralelo,
    divisor_voltaje,
    divisor_corriente,
    ley_kirchhoff_corriente,
    ley_kirchhoff_voltaje,
    corriente_diodo,
    corriente_transistor_emisor,
    corriente_base,
    ganancia_amplificador,
    ganancia_db_electronica,
    ancho_banda_ganancia,
    amplificador_inversor,
    amplificador_no_inversor,
    integrador_rc,
    filtro_rc_pasa_bajos,
    filtro_rl_pasa_altos,
    resonancia_cuadrado,
    factor_calidad_cuadrado,
    frecuencia_corte_9,
    impedancia_rc,
    impedancia_rl,
    impedancia_rlc,
    resonancia_lc_cuadrado,
    punto_q_transistor,
    transconductancia,
    rms_cuadrado,
    pico_desde_rms_cuadrado,
    factor_rizo,
    constantes_electronica,
)
from .telecomunicaciones import (
    SEMILLA_9_TELECOM,
    F_REF_9,
    modulacion_am,
    modulacion_fm,
    modulacion_pm,
    modulacion_ask,
    modulacion_fsk,
    modulacion_psk,
    modulacion_qam,
    ancho_banda_am,
    ancho_banda_fm,
    capacidad_shannon_helicoidal,
    relacion_snr,
    snr_db_helicoidal,
    figura_ruido_db,
    ganancia_antena,
    ganancia_db_telecom_helicoidal,
    potencia_recibida,
    apertura_antena,
    dipolo_longitud,
    perdida_espacio_libre_cuadrado,
    modelo_hata_simplificado,
    eficiencia_espectral,
    throughput,
    constantes_telecom,
)
from .energia import (
    C_9,
    G_9,
    FACTOR_EMISION_9,
    EFICIENCIA_SOLAR_9,
    CP_9,
    EFICIENCIA_HIDRO_9,
    potencia_solar,
    energia_solar_diaria,
    angulo_solar_reticula,
    irradiancia_cuadrado,
    potencia_eolica,
    limite_betz,
    velocidad_optima,
    energia_eolica_anual,
    potencia_hidro,
    energia_potencial_agua,
    energia_mareomotriz,
    energia_geotermica,
    energia_fision,
    energia_fusion,
    energia_enlace_nuclear,
    energia_bateria,
    energia_cinetica_volante,
    energia_potencial_gravitatoria,
    energia_compresion_aire_cuadrado,
    consumo_energetico,
    eficiencia_energetica,
    ahorro_energetico,
    huella_carbono,
    retorno_energetico,
    constantes_energia,
)

# # ============================================================
# FASE 14 — ROBÓTICA Y AUTOMATIZACIÓN
# ============================================================

# ============================================================
# FASE 14 — ROBÓTICA Y AUTOMATIZACIÓN
# ============================================================

# ------------------------------------------------------------
# ROBÓTICA CANÓNICA (Fraction puro)
# ------------------------------------------------------------
from .robotica import (
    # Constantes
    THETA9_ROB,
    FACTOR_H9 as FACTOR_H9_ROB,
    G_9 as G_9_ROB,
    # Cinemática directa
    matriz_rotacion_helicoidal,
    cinematica_directa_2d,
    cinematica_directa_3d,
    matriz_dh_helicoidal,
    transformacion_homogenea,
    # Cinemática inversa
    cinematica_inversa_2d_cuadrado,
    jacobiano_2d,
    determinante_jacobiano,
    es_singularidad,
    # Dinámica
    matriz_inercia_2d,
    terminos_coriolis_2d,
    terminos_gravitacionales_2d,
    # Control
    PID_robot,
    # Planificación
    interpolacion_lineal_helicoidal,
    trayectoria_espiral_canonica,
    # Sensores y actuadores
    resolucion_encoder,
    velocidad_motor_dc,
    fuerza_actuador_lineal,
    # Robótica móvil
    cinematica_diferencial,
    odometria,
    filtro_kalman_1d,
    # Constantes
    constantes_robotica,
)

# ------------------------------------------------------------
# ROBÓTICA UTILIDADES (uso variable: math, numpy, scipy)
# ------------------------------------------------------------
from .robotica_utils import (
    cinematica_inversa_2d,
    ecuacion_dinamica,
    control_lqr,
    trayectoria_espiral,
    planificacion_trapezoidal,
)

# ------------------------------------------------------------
# AUTOMATIZACIÓN
# ------------------------------------------------------------
from .automatizacion import (
    # Constantes
    THETA9_AU, CERO_9,
    FACTOR_H9,
    NIVELES_SCADA_9, ZONAS_HMI_9, GDL_MAX_9, ESTACIONES_9,
    # Sensores
    resolucion_encoder as resolucion_encoder_auto,
    resolucion_potenciometro,
    respuesta_termopar, resistencia_rtd,
    sensor_presion, caudal,
    acondicionamiento_filtro_rc,
    ganancia_amplificador_instrumentacion,
    # Controladores
    PLC_helicoidal, PID_helicoidal,
    sintonizacion_ziegler_nichols, control_difuso,
    # Actuadores
    velocidad_motor_dc as velocidad_motor_dc_auto,
    paso_motor_paso_a_paso,
    fuerza_cilindro, frecuencia_variador,
    # Redes
    latencia_red, ancho_banda_modbus,
    throughput_ethernet, tiempo_ciclo_scada,
    # SCADA / HMI
    niveles_scada, resolucion_hmi, zonas_hmi,
    # Robótica industrial
    grados_libertad_max, estaciones_manufactura,
    throughput_celula,
    # Industria 4.0
    tecnologias_industria_4_0, tipos_dispositivos_iiot,
    gemelo_digital, latencia_iiot,
    # Ecuación diferencial y estabilidad
    ecuacion_diferencial_lazo, es_estable_helicoidal,
    matriz_pid_helicoidal,
    # Constantes
    constantes_automatizacion,
)

# ============================================================
# FASE 15 — GEOFÍSICA HELICOIDAL
# ============================================================

from .geofisica import (
    # Constantes
    R_T_9, M_T_9, G_9, G_T_9, RHO_T_9,
    OMEGA_T_9, C_S9_GEO, CAPAS_TIERRA,
    # Estructura
    densidad_media, gravedad_superficial,
    radio_terrestre, masa_terrestre, capa_a_profundidad,
    # Sismología
    velocidad_onda_P, velocidad_onda_S_cuadrado,
    relacion_vP_vS_cuadrado,
    magnitud_sismo, energia_sismo_cuadrado, frecuencia_sismo_k,
    tiempo_viaje, ley_snell_sin_theta2,
    # Geomagnetismo
    campo_geomagnetico, momento_dipolar,
    tiempo_inversion_geomagnetica, declinacion_magnetica_cuadrado,
    # Geotermia
    gradiente_geotermico, flujo_geotermico, numero_rayleigh,
    # Geodesia
    distancia_geodesica_cuadrado, geoide_constante,
    # Mareas
    marea_helicoidal, periodo_marea,
    rotacion_terrestre, periodo_rotacion, tiempo_precesion,
    # Tectónica
    velocidad_placa, velocidad_subduccion, velocidad_dorsal,
    deriva_continental, ciclo_wilson,
    # Dualidad
    radio_plano_9, radio_esferico_9,
    # Constantes
    constantes_geofisicas,
)

# ============================================================
# FASE 16 — RAÍCES, CURVAS HELICOIDALES Y SÓLIDOS EXTRA
# ============================================================

from .raices_canonicas import (
    raiz_cuadrada_canonica,
    raiz_n_canonica,
    potencia_racional,
    phi9_potencia_racional,
    phi9_potencia_decimal,
    raiz_de_2,
    raiz_de_3,
    raiz_de_5,
    raiz_de_9_exacta,
    raiz_de_phi9,
    es_cuadrado_perfecto,
    es_potencia_n_perfecta,
    PRECISION_DEFECTO,
    PRECISION_ALTA,
)

from .curvas_helicoidales import (
    # Cap. 6 — Espirales
    espiral_logaritmica as curva_espiral_log,
    espiral_arquimedes,
    espiral_fermat,
    rosa_polar,
    cardioide,
    lemniscata,
    espiral_fibonacci,
    # Cap. 7 — Figuras nuevas
    figura_torsion,
    figura_universal,
    figura_codo_real,
    # Utilidades
    muestrear_curva,
    CURVAS_HELICOIDALES,
    listar_curvas,
    obtener_curva,
    generar_puntos_curva,
    ALPHA9 as ALPHA9_TORSION,
    CODO_REAL,
)

from .solidos_extra import (
    # Familias genéricas
    prisma_nsils,
    aristas_prisma,
    piramide_nsils,
    aristas_piramide,
    cilindro_nsils,
    cono_nsils,
    anillo_cromatico,
    cilindro_cromatico,
    aristas_cromatico,
    # Espirales 3D
    espiral_log_3d,
    espiral_arquimedes_3d,
    espiral_fermat_3d,
    rosa_polar_3d,
    cardioide_3d,
    figura_torsion_3d,
    figura_codo_real_3d,
    aristas_espiral,
    # Catálogo
    SOLIDOS_EXTRA,
    listar_solidos_extra,
    obtener_solido_extra,
    generar_vertices_extra,
    generar_aristas_extra,
    categorias_solidos_extra,
)


# ============================================================
# METADATOS
# ============================================================

__version__ = "2.2.0"
__author__ = "J. Inostroza P."

__all__ = [
    # ============================================
    # FASE 1-4: NÚCLEO Y FUNDAMENTOS
    # ============================================
    "PHI9", "PI9", "T9", "E9", "N09",
    "F0", "CS9", "C9", "U9", "THETA9",
    "NOMBRES",
    "H9",
    "multiplicar", "sumar", "restar", "dividir",
    "a_base9", "a_base10",
    "formatear_base9", "formatear_base10",
    "sin9", "cos9", "tan9", "identidad_pitagorica",
    "V9", "neg9", "and9", "or9", "imp9", "iff9",
    "es_verdadero", "tabla_verdad",
    "espiral_logaritmica", "circunferencia_helicoidal", "recta_helicoidal",
    "poligono_helicoidal", "distancia_helicoidal_cuadrado",
    "cuadratura_circulo", "triseccion_angulo", "duplicacion_cubo",
    "pitagoras_helicoidal_cuadrado", "suma_angulos_triangulo",
    "area_circulo_helicoidal", "ecuacion_maestra",
    "derivada_helicoidal", "integral_helicoidal",
    "derivada_phi9x", "derivada_sin9",         "derivada_cos9", "derivada_xn",
    "integral_xn", "integral_phi9x", "integral_sin9",         "integral_cos9",
    "regla_cadena_helicoidal",        "teorema_fundamental_calculo",
    "ecuacion_diferencial_basica",
    "factor_radial", "factor_angular",
    "CERO9", "E9_CALC", "FACTOR_TRIG", "PASO_9", "H_9",
    "NOTAS", "A_SECUENCIA", "F_CLOCK_9", "FS_9",
    "N_OCTAVAS", "N_NOTAS",
    "frecuencia_canonica", "frecuencia_mi",
    "frecuencia_desde_nota", "notas_de_octava",
    "octava_de_frecuencia",
    "frecuencia_desplazada", "rango_desplazado",
    "matriz_completa", "matriz_completa_float",
    "mostrar_matriz", "mostrar_matriz_exacta",
    "verificar_matriz_canonica",
    "graficar_espiral", "graficar_poligono",
    "graficar_matriz_frecuencial", "graficar_sin9_cos9",
    "vector_helicoidal", "norma_helicoidal_cuadrado",
    "producto_interno_helicoidal", "son_ortogonales",
    "matriz_helicoidal", "matriz_identidad_helicoidal",
    "suma_matrices_helicoidal", "producto_matrices_helicoidal",
    "determinante_helicoidal", "inversa_helicoidal",
    "traspuesta_helicoidal", "matriz_rotacion_helicoidal",
    "onda_helicoidal", "longitud_onda_helicoidal",
    "periodo_helicoidal", "frecuencia_angular", "onda_2d",
    "frecuencia_fundamental", "velocidad_sonido",
    "impedancia_acustica", "intensidad_acustica",
    "nivel_intensidad", "frecuencias_octava",
    "energia_cinetica", "energia_potencial", "energia_total",
    "fuerza_newton_helicoidal", "momentum_lineal", "constantes_fisicas",
    "radio_plano", "radio_esferico",
    "generar_espiral_plana", "generar_espiral_esferica",
    "verificar_invariancia", "distancia_helicoidal",
    "grafico_espiral_3d", "grafico_espiral_plana",
    "grafico_matriz_frecuencial_3d", "grafico_onda_3d",
    "generar_tono", "reproducir_tono",
    "reproducir_nota", "reproducir_octava", "guardar_wav",
    "exportar_csv", "exportar_matriz_frecuencial",
    "exportar_constantes", "exportar_pdf_matriz",

    # ============================================
    # FASE 6: ESTADÍSTICA
    # ============================================
    "media_helicoidal", "mediana_helicoidal", "moda_helicoidal",
    "varianza_helicoidal", "desviacion_estandar_helicoidal",
    "rango_helicoidal", "coeficiente_variacion_helicoidal",
    "covarianza_helicoidal", "correlacion_helicoidal",
    "distribucion_uniforme_helicoidal", "distribucion_normal_helicoidal",
    "frecuencia_observada", "frecuencia_relativa",
    "momento_helicoidal", "asimetria_helicoidal", "curtosis_helicoidal",
    "resumen_estadistico",

    # ============================================
    # FASE 7: TOPOLOGÍA, EDO, OPTIMIZACIÓN, SERIES
    # ============================================
    "EspacioTopologicoHelicoidal",
    "distancia_topologica_cuadrado", "distancia_helicoidal_pura_cuadrado",
    "bola_abierta",
    "funcion_continua_helicoidal",
    "es_abierto_helicoidal", "es_cerrado_helicoidal",
    "clausura_helicoidal", "interior_helicoidal", "frontera_helicoidal",
    "es_compacto_helicoidal", "es_conexo_helicoidal",
    "grupo_fundamental_circulo", "grupo_fundamental_esfera",
    "puntos_espiral_topologica",
    "constantes_topologia",
    "euler_helicoidal", "runge_kutta_4_helicoidal",
    "oscilador_helicoidal_edo",
    "oscilador_radial_edo","factor_radial",     "factor_angular",
    "PASO_9", "H_9","oscilador_radial_inverso_edo",
    "oscilador_angular_edo",
    "ecuacion_onda_helicoidal",
    "sistema_lineal_helicoidal", "ecuacion_diferencial_basica",
    "PASO_9", "H_9",
    "descenso_gradiente_helicoidal", "gradiente_numerico_helicoidal",
    "newton_helicoidal", "biseccion_helicoidal",
    "multiplicadores_lagrange_helicoidal", "busqueda_lineal_helicoidal",
    "fibonacci_helicoidal",
    "fibonacci_helicoidal_binet",         "fibonacci_helicoidal_inversa",
"sucesion_geometrica_helicoidal",
    "sucesion_aritmetica_helicoidal", "suma_geometrica_helicoidal",
    "suma_armonica_helicoidal", "serie_exponencial_helicoidal",
    "serie_seno_helicoidal", "serie_coseno_helicoidal",
    "coeficientes_fourier_helicoidales", "reconstruir_fourier_helicoidal",
    "serie_converge", "razon_convergencia",
    "oscilador_radial",
    "oscilador_radial_inverso",
    "oscilador_angular",
    "oscilador_helicoidal",
    "periodo_helicoidal",
    "frecuencia_helicoidal",
    "energia_radial",
    "PERIODO_ANGULAR_9",
    "PASO_ANGULAR_9",
    "N_PASOS_POR_CICLO",
    "OMEGA_9",

    # ============================================
    # FASE 8: ÁLGEBRA ABSTRACTA, GEOM. DIF., GRAFOS, PROBABILIDAD
    # ============================================
    "GrupoHelicoidal", "GrupoAbelianoHelicoidal", "AnilloHelicoidal",
    "homomorfismo_grupos", "isomorfismo_grupos",
    "grupo_ciclico_helicoidal", "grupo_multiplicativo_helicoidal",
    "orden_elemento_helicoidal",
    "curva_espiral", "derivada_numerica",
    "tangente_curva", "tangente_curva_cuadrado",
    "producto_vectorial_3d", "producto_punto_3d", "norma_cuadrado_3d",
    "curvatura_cuadrado", "torsion_cuadrado",
    "superficie_helicoidal", "metrica_helicoidal", "longitud_arco_cuadrado",
    "GrafoHelicoidal", "bfs_helicoidal", "dfs_helicoidal",
    "camino_mas_corto", "es_arbol",
    "colorear_helicoidal", "numero_cromatico_aproximado",
    "grafo_ciclo_helicoidal", "grafo_completo_helicoidal", "grafo_espiral_helicoidal",
    "EspacioProbabilidadHelicoidal",
    "probabilidad_condicional", "teorema_bayes", "son_independientes",
    "uniforme_helicoidal", "normal_helicoidal",
    "binomial_helicoidal", "poisson_helicoidal", "exponencial_helicoidal",
    "esperanza_discreta", "varianza_discreta", "desviacion_estandar",
    "cadena_markov_helicoidal", "camino_aleatorio_helicoidal",
    "simulacion_monte_carlo_helicoidal",

    # ============================================
    # FASE 9: TEORÍA DE NÚMEROS, CATEGORÍAS, COMPLEJO,
    #         INFORMACIÓN, ML, CRIPTO
    # ============================================
    "es_primo", "criba_eratostenes", "primos_gemelos",
    "factorizar", "mcd", "mcm",
    "phi_euler", "tau_divisores", "sigma_divisores",
    "mod_inverso", "teorema_chino_restos", "diofantina_lineal",
    "CategoriaHelicoidal", "FunctorHelicoidal",
    "TransformacionNaturalHelicoidal",
    "categoria_conjuntos", "categoria_grupos_helicoidal",
    "functor_identidad", "producto_categorico", "coproducto_categorico",
    "limite_categorico", "colimite_categorico",
"E9_AC",
    "suma_compleja", "resta_compleja", "producto_complejo",
    "division_compleja", "modulo_complejo_cuadrado",
    "conjugado_complejo", "argumento_reticula", "forma_polar_cuadrado",
    "derivada_compleja", "es_holomorfa", "integral_contorno_circulo",
    "exp_complejo", "log_complejo",
    "euler_formula",
    "residuo", "teorema_residuos", "constantes_analisis_complejo",
    "entropia_shannon", "entropia_helicoidal", "entropia_datos",
    "informacion_mutua", "codigo_huffman", "longitud_media_codigo",
    "capacidad_canal_shannon", "capacidad_canal_helicoidal",
    "razon_compresion", "redundancia",
    "divergencia_kl", "entropia_cruzada",
    "regresion_lineal_helicoidal", "predecir_lineal", "sigmoide",
    "regresion_logistica_helicoidal", "predecir_logistica",
    "RedNeuronalHelicoidal", "k_means_helicoidal",
    "mse", "precision", "matriz_confusion",
    "generar_claves_rsa", "cifrar_rsa", "descifrar_rsa",
    "diffie_hellman",
    "hash_sha256", "hash_sha512", "hash_md5",
    "cifrado_cesar", "descifrar_cesar", "cifrado_xor",
    "suma_puntos_curva_eliptica", "multiplicacion_escalar_curva",
    "cifrado_vigenere", "descifrar_vigenere",

    # ============================================
    # FASE 10: EDP, SEÑALES, EM, CUÁNTICA, ALGORITMOS, FLUIDOS
    # ============================================
    "ecuacion_calor_1d", "ecuacion_onda_1d", "ecuacion_laplace_2d",
    "ecuacion_schrodinger_1d", "elementos_finitos_1d",
    "dft_helicoidal", "fft_helicoidal", "ifft_helicoidal",
    "espectro_potencia", "filtro_pasa_bajos", "filtro_pasa_altos",
    "filtro_pasa_banda", "convolucion_helicoidal", "correlacion_cruzada",
    "autocorrelacion", "ventana_hamming", "ventana_hann",
    "ventana_blackman", "ventana_helicoidal", "espectrograma",
    "wavelet_haar", "frecuencia_dominante", "snr",
    "constantes_em", "fuerza_coulomb", "campo_electrico",
    "potencial_electrico", "ley_gauss_flujo", "campo_magnetico_hilo",
    "campo_magnetico_solenoide", "fem_inducida", "onda_em_1d",
    "campo_magnetico_onda", "vector_poynting_canonico,", "intensidad_onda_em",
    "maxwell_gauss", "maxwell_gauss_magnetico", "maxwell_faraday",
    "maxwell_ampere", "ley_ohm", "ley_kirchhoff_corriente",
    "ley_kirchhoff_voltaje", "impedancia_rc", "impedancia_rl",
    "impedancia_rlc", "resonancia_lc_cuadrado,", "potencia_electrica",
    "ley_snell", "coeficiente_reflexion", "coeficiente_transmision",
    "HBAR_9", "ALPHA_9", "E9_Q", "NORMALIZACION_9",     "NIVELES_CANON",
    "qubit", "qubit_0", "qubit_1", "qubit_2",
    "qubit_mas", "qubit_menos",
    "estado_bell", "estado_bell_psi_menos",
    "operador_posicion", "operador_momento",
    "operador_pauli_x", "operador_pauli_z",
    "conmutador",
    "puerta_x", "puerta_z", "puerta_h",
    "producto_matrices", "producto_tensor",
    "niveles_energia_hidrogeno",
    "transicion_energia", "frecuencia_transicion",
    "incertidumbre_heisenberg",
    "espin_1_2", "rotar_espin",
    "es_entrelazado", "fidelidad",
    "schrodinger_1d_estado", "densidad_probabilidad",
    "bubble_sort", "merge_sort", "quick_sort", "ordenamiento_helicoidal",
    "busqueda_lineal", "busqueda_binaria", "busqueda_binaria_helicoidal",
    "fibonacci_dp", "mochila_01", "subsecuencia_comun_mas_larga",
    "dijkstra", "prim_mst", "distancia_levenshtein", "kmp_busqueda",
    "numero_reynolds", "regimen_flujo", "numero_mach", "regimen_mach",
    "presion_bernoulli", "caudal", "ecuacion_continuidad",
    "ley_poiseuille", "ley_stokes", "velocidad_terminal",
    "velocidad_onda_gravedad", "velocidad_onda_capilar",
    "velocidad_sound_fluido", "velocidad_sonido_base9",
    "navier_stokes_1d", "ecuacion_continuidad_fluido",
    "flujo_potencial_uniforme", "flujo_potencial_fuente",
    "flujo_potencial_vortice", "espesor_capa_limite", "coeficiente_friccion",

    # ============================================
    # FASE 11: RELATIVIDAD, COSMOLOGÍA, TERMO, CONTROL, QUÍMICA, BIO
    # ============================================
    "C_9", "G_9", "HBAR_9", "ALPHA_9",
    "gamma_cuadrado",  "gamma_lorentz_helicoidal_cuadrado",
    "contraccion_longitud_cuadrado", "contraccion_volumen_cuadrado",
    "dilatacion_tiempo_cuadrado",
    "transformacion_lorentz", "composicion_velocidades",
    "intervalo_espaciotiempo_cuadrado",
    "masa_relativista_cuadrado", "momento_relativista_cuadrado",
    "energia_total_cuadrado", "energia_reposo",
    "energia_reposo_cuadrado", "energia_momento_cuadrado",
    "energia_umbral",
    "tiempo_propio_cuadrado", "paradoja_gemelos_cuadrado",
    "doppler_relativista_cuadrado",
    "radio_schwarzschild", "tiempo_gravitacional_cuadrado",
    "curvatura_escalar_traza", "velocidad_limite",
    "constantes_relatividad",
    "H0_9", "G_9", "C_9", "T_CMB_9",
    "OMEGA_MATERIA", "OMEGA_RADIACION", "OMEGA_VACIO", "OMEGA_TOTAL",
    "N_ESPECTRAL", "X_HIDROGENO", "Y_HELIO",
    "constante_hubble", "densidad_critica",
    "parametro_densidad", "parametro_densidad_materia",
    "parametro_densidad_radiacion", "parametro_densidad_vacio",
    "densidad_total",
    "ecuacion_friedmann",
    "factor_escala", "factor_escala_vacio",
    "factor_escala_materia_cuadrado", "factor_escala_radiacion_cuadrado",
    "edad_universo",
    "redshift", "factor_escala_desde_z", "velocidad_recesion",
    "temperatura_cmb", "temperatura_universo",
    "abundancia_hidrogeno", "abundancia_helio",
    "densidad_materia_oscura", "densidad_energia_oscura",
    "densidad_energia_9", "escalado_densidad",
    "funcion_correlacion", "espectro_potencia",
    "horizonte_particula", "horizonte_evento",
    "distancia_comovil", "tiempo_conformacional",
    "constantes_cosmologicas",
    "R_9", "K_B_9", "SIGMA_9", "CERO_9", "T_REF_9",
    "log9_exacto",
    "primera_ley", "segunda_ley_entropia", "tercera_ley", "ley_cero",
    "ley_cero_helicoidal",
    "ecuacion_gases_ideales", "energia_interna_gas_ideal", "entalpia",
    "proceso_isotermo", "proceso_adiabatico", "proceso_isocoro", "proceso_isobaro",
    "proceso_politropico", "trabajo_isotermo",
    "entropia_boltzmann", "entropia_cambio_gas", "entropia_mezcla",
    "ciclo_carnot", "trabajo_carnot", "cop_refrigerador", "cop_bomba_calor",
    "conduccion_calor", "conveccion_calor", "radiacion_stefan_boltzmann",
    "ley_newton_enfriamiento",
    "energia_libre_helmholtz", "energia_libre_gibbs",
    "entalpia_libre", "potencial_gran_canonico",
    "constantes_termodinamicas",
    "E9_CTRL", "T_ESTAB_9", "TOL_9_CTRL",
    "transformada_laplace",
    "laplace_escalon", "laplace_exponencial",
    "laplace_seno", "laplace_coseno", "laplace_retardo",
    "SistemaControl",
    "sistema_primer_orden", "sistema_segundo_orden",
    "sistema_integrador", "sistema_retardo",
    "frecuencia_natural_9",
    "PID",
    "criterio_routh_hurwitz", "margen_ganancia",
    "estabilidad_helicoidal",
    "respuesta_escalon", "tiempo_establecimiento",
    "sobreimpulso", "error_estado_estacionario",
    "constantes_control",
    "R_9", "K_B_9", "N_A_9", "E_9_Q", "E_ION_H_9",
    "NIVELES_CANON", "PH_NEUTRO_9",
    "numero_atomico_helicoidal", "niveles_energia_atomico",
    "configuracion_electronica",
    "energia_enlace_coulomb_cuadrado",
    "energia_enlace_covalente_cuadrado",
    "longitud_enlace", "angulo_enlace_helicoidal",
    "velocidad_reaccion", "ecuacion_arrhenius", "equilibrio_kc",
    "constante_equilibrio_gibbs",
    "ley_henry", "ley_raoult",
    "entalpia_reaccion", "entropia_reaccion",
    "energia_libre_gibbs", "espontaneidad",
    "ph_desde_concentracion", "poh_desde_concentracion",
    "ph_desde_poh",
    "constante_acidez_desde_Ka", "buffer_hasselbalch",
    "ph_neutro",
    "vida_media_primer_orden", "vida_media_segundo_orden",
    "constantes_quimicas",
    "F_CARDIACA_9", "F_RESPIRATORIA_9", "C_S9_TEJIDO", "F_ADN_9", "E9_BIO",
    "estructura_adn", "apareamiento_bases", "complementario",
    "transcripcion", "traduccion_codones",
    "energia_plegamiento", "ecuacion_michaelis_menten",
    "frecuencia_resonancia_proteina",
    "frecuencia_alelica", "ecuacion_crecimiento_logistico",
    "tiempo_duplicacion_poblacion", "ecuacion_gompertz",
    "frecuencia_cardiaca_base9", "frecuencia_respiratoria_base9",
    "frecuencia_cardiaca_octava", "ritmo_circadiano",
    "fotosintesis", "respiracion_celular", "eficiencia_energetica",
    "potencial_membrana", "ecuacion_hodgkin_huxley", "potencial_accion",
    "velocidad_sonido_tejido", "velocidad_sonido_agua",
    "velocidad_sonido_hueso", "impedancia_acustica_tejido",
    "constantes_biologicas",

    # ============================================
    # FASE 12: GEOM. ALGEBRAICA, MEDIDA, FUNCIONAL,
    #          NUDOS, REPRESENTACIONES, CUÁNTICA, PRUEBAS
    # ============================================
    "polinomio_homogeneo", "evaluar_polinomio", "variedad_afin", "anillo_polinomios",
    "curva_eliptica_cuadrado", "curva_fermat",
    "parabola_helicoidal", "hiperbola_helicoidal_cuadrado",
    "ideal_generado", "base_grobner_simple", "division_polinomios",
    "punto_proyectivo", "recta_proyectiva", "interseccion_rectas", "plano_proyectivo",
    "superficie_cuadrica", "superficie_helicoidal_algebraica",
    "dimension_variedad", "grado_curva",
    "SigmaAlgebra", "Medida",
    "medida_lebesgue_intervalo", "medida_dirac", "medida_contadora",
    "integral_lebesgue", "integral_simple",
    "es_medible_cero", "casi_todas_partes",
    "convergencia_casi_segura", "convergencia_en_medida",
    "teorema_convergencia_monotona", "teorema_convergencia_dominada",
    "EspacioBanach", "EspacioHilbert", "OperadorLineal",
    "operador_identidad", "operador_adjunto", "operador_autoadjunto", "operador_unitario",
    "espectro_operador", "radio_espectral", "resolvente",
    "teorema_hahn_banach", "teorema_aplicacion_abierta", "teorema_grafico_cerrado",
    "norma_lp", "norma_l_infinito", "espacio_lp",
    "base_ortogonal", "proyeccion_ortogonal",
    "nudo_trivial", "nudo_trefoil", "nudo_figura_ocho", "nudo_cinco",
    "polinomio_alexander", "polinomio_jones", "polinomio_homfly",
    "numero_cruces", "genero_nudo", "es_nudo_alternante", "es_nudo_prime",
    "suma_conectada", "reflexion_nudo", "inversion_nudo",
    "enlace_hopf", "enlace_borromeo", "numero_enlazamiento",
    "grupo_fundamental_nudo", "parametrizacion_trefoil", "parametrizacion_figura_ocho",
    "Representacion", "representacion_trivial", "representacion_regular",
    "representacion_z2", "representacion_z3",
    "caracter", "tabla_caracteres", "es_irreducible", "descomposicion_irreducible",
    "su2_generadores", "conmutador_lie", "verificar_algebra_lie",
    "representacion_su2", "espin_operadores", "teorema_peter_weyl",
    "qubit", "qubit_0", "qubit_1", "qubit_mas", "qubit_menos", "medir_qubit",
    "puerta_x", "puerta_y", "puerta_z", "puerta_h", "puerta_s", "puerta_t",
    "puerta_rotacion_y", "puerta_cnot", "puerta_cz",
    "producto_tensor", "estado_bell", "estado_bell_psi_menos", "medir_2qubits",
    "algoritmo_deutsch", "algoritmo_teleportacion",
    "algoritmo_grover", "algoritmo_shor", "qft",
    "entropia_von_neumann", "es_entrelazado", "fidelidad",
    "Secuente", "regla_axioma", "regla_corte",
    "regla_introduccion_conjuncion", "regla_eliminacion_conjuncion",
    "regla_introduccion_disyuncion", "regla_eliminacion_disyuncion",
    "regla_introduccion_implicacion", "regla_eliminacion_implicacion",
    "Tipo", "TipoFuncion", "TipoProducto", "TipoSuma",
    "curry_howard", "termino_identidad", "termino_composicion", "termino_aplicacion",
    "verificar_prueba", "prueba_valida",
    "teorema_deduccion", "teorema_completitud",
    "teorema_incompletitud", "teorema_corte_eliminacion",

    # --- Fase 13: Economía ---
    "demanda_lineal", "oferta_lineal", "equilibrio_mercado",
    "elasticidad_precio", "excedente_consumidor", "excedente_productor",
    "pib", "deflactor_pib", "inflacion", "tasa_desempleo",
    "multiplicador_keynesiano", "curva_phillips",
    "utilidad_cobb_douglas", "costo_total", "costo_medio", "costo_marginal",
    "beneficio", "punto_equilibrio_empresa",
    "modelo_solow", "estado_estacionario",
    "funcion_produccion_cobb_douglas", "ecuacion_fisher",
    "valor_presente_neto", "tasa_interna_retorno",

    # --- Fase 13: Finanzas ---
    "interes_simple", "interes_compuesto", "interes_continuo",
    "tasa_efectiva_anual", "valor_presente", "valor_futuro", "anualidad_pago",
    "rendimiento_esperado", "varianza_portafolio", "desviacion_portafolio",
    "sharpe_ratio", "beta_activo", "capm",
    "black_scholes_call", "black_scholes_put", "paridad_call_put", "delta_call",
    "valor_en_riesgo", "var_historico", "maximo_drawdown",
    "valoracion_dividendos", "valoracion_flujos_libres", "precio_beneficio",

    # --- Fase 13: Lingüística ---
    "contar_silabas", "contar_fonemas", "es_aguda",
    "plural_es", "genero_es", "analizar_morfologia",
    "analizar_oracion", "es_pregunta", "es_exclamacion",
    "similitud_jaccard", "frecuencia_palabras", "palabras_mas_frecuentes",
    "longitud_media_palabras", "indice_legibilidad",
    "diversidad_lexica", "entropia_texto",
    "alfabeto_morse", "texto_a_morse",

    # --- Fase 13: Psicología ---
    "condicionamiento_clasico", "condicionamiento_operante",
    "curva_aprendizaje", "ley_practica", "olvido_ebbinghaus",
    "capacidad_memoria_corto_plazo", "chunking", "curva_posicion_serial",
    "tiempo_reaccion_ley_hick", "ley_stevens", "ley_weber_fechner",
    "umbral_diferencial", "modelo_rescorla_wagner",
    "utilidad_esperada", "aversion_riesgo", "teoria_prospectos",
    "modelo_circumplejo", "intensidad_emocional",
    "big_five", "mbti",

    # --- Fase 13: Resistencia de materiales ---
    "esfuerzo", "deformacion", "ley_hooke", "modulo_young",
    "modulo_poisson", "modulo_corte",
    "momento_flector_carga_puntual", "deflexion_max_carga_puntual",
    "deflexion_max_carga_distribuida", "esfuerzo_flexion",
    "esfuerzo_torsion", "angulo_torsion",
    "momento_polar_inercia_circulo", "momento_inercia_rectangulo",
    "carga_critica_euler", "esbeltez",
    "ley_basquin", "ley_coffin_manson", "vida_fatiga",
    "factor_intensidad_esfuerzo", "tenacidad_fractura",

    # --- Fase 13: Electrónica ---
    "E9_ELEC", "V_T_9", "I_S_9",
    "ley_ohm", "potencia_electrica",
    "resistencias_serie", "resistencias_paralelo",
    "capacitores_serie", "capacitores_paralelo",
    "inductores_serie", "inductores_paralelo",
    "divisor_voltaje", "divisor_corriente",
    "ley_kirchhoff_corriente", "ley_kirchhoff_voltaje",
    "corriente_diodo", "corriente_transistor_emisor", "corriente_base",
    "ganancia_amplificador", "ganancia_db_electronica", "ancho_banda_ganancia",
    "amplificador_inversor", "amplificador_no_inversor", "integrador_rc",
    "filtro_rc_pasa_bajos", "filtro_rl_pasa_altos",
    "resonancia_cuadrado", "factor_calidad_cuadrado", "frecuencia_corte_9",
    "impedancia_rc", "impedancia_rl", "impedancia_rlc",
    "resonancia_lc_cuadrado",
    "punto_q_transistor", "transconductancia",
    "rms_cuadrado", "pico_desde_rms_cuadrado", "factor_rizo",
    "constantes_electronica",

    # --- Fase 13: Telecomunicaciones ---
    "SEMILLA_9_TELECOM", "F_REF_9",
    "modulacion_am", "modulacion_fm", "modulacion_pm",
    "modulacion_ask", "modulacion_fsk", "modulacion_psk", "modulacion_qam",
    "ancho_banda_am", "ancho_banda_fm",
    "capacidad_shannon_helicoidal",
    "relacion_snr", "snr_db_helicoidal", "figura_ruido_db",
    "ganancia_antena", "ganancia_db_telecom_helicoidal",
    "potencia_recibida", "apertura_antena", "dipolo_longitud",
    "perdida_espacio_libre_cuadrado", "modelo_hata_simplificado",
    "eficiencia_espectral", "throughput",
    "constantes_telecom",

    # --- Fase 13: Energía ---
     "C_9", "G_9", "FACTOR_EMISION_9",     "EFICIENCIA_SOLAR_9",
    "CP_9", "EFICIENCIA_HIDRO_9",
    "potencia_solar", "energia_solar_diaria", "angulo_solar_reticula", "irradiancia_cuadrado",
    "potencia_eolica", "limite_betz", "velocidad_optima", "energia_eolica_anual",
    "potencia_hidro", "energia_potencial_agua",
    "energia_mareomotriz", "energia_geotermica",
    "energia_fision", "energia_fusion", "energia_enlace_nuclear",
    "energia_bateria", "energia_cinetica_volante",
    "energia_potencial_gravitatoria", "energia_compresion_aire_cuadrado",
    "consumo_energetico", "eficiencia_energetica", "ahorro_energetico",
    "huella_carbono", "retorno_energetico",
    "constantes_energia",

    # --- Fase 14: Robótica ---
    "THETA9_ROB", "FACTOR_H9_ROB",     "FACTOR_H9", "G_9_ROB",  
    "matriz_rotacion_helicoidal",
    "cinematica_directa_2d", "cinematica_directa_3d", "matriz_dh_helicoidal", "transformacion_homogenea",
    "cinematica_inversa_2d_cuadrado", "jacobiano_2d",
    "determinante_jacobiano", "es_singularidad",
    "matriz_inercia_2d", "terminos_coriolis_2d",
    "terminos_gravitacionales_2d",
    "PID_robot",
        "interpolacion_lineal_helicoidal", "trayectoria_espiral_canonica",
    "resolucion_encoder",
    "velocidad_motor_dc",
    "fuerza_actuador_lineal",
    "cinematica_diferencial", "odometria", "filtro_kalman_1d",
    "constantes_robotica",

    # --- Fase 14: Robótica (utilidades: math, numpy, scipy) ---
    "cinematica_inversa_2d",
    "ecuacion_dinamica",
    "control_lqr",
    "trayectoria_espiral",
    "planificacion_trapezoidal",

    # --- Fase 14: Automatización ---
     "THETA9_AU", "CERO_9", "FACTOR_H9",
    "NIVELES_SCADA_9", "ZONAS_HMI_9", "GDL_MAX_9", "ESTACIONES_9",
    # Sensores
    "resolucion_encoder", "resolucion_potenciometro",
    "respuesta_termopar", "resistencia_rtd",
    "sensor_presion", "caudal",
    "acondicionamiento_filtro_rc",
    "ganancia_amplificador_instrumentacion",
    # Controladores
    "PLC_helicoidal", "PID_helicoidal",
    "sintonizacion_ziegler_nichols", "control_difuso",
    "velocidad_motor_dc_auto", "paso_motor_paso_a_paso",
    "fuerza_cilindro", "frecuencia_variador",
    "latencia_red", "ancho_banda_modbus",
    "throughput_ethernet", "tiempo_ciclo_scada",
    "niveles_scada", "resolucion_hmi", "zonas_hmi",
    "grados_libertad_max", "estaciones_manufactura",
    "throughput_celula",
    "tecnologias_industria_4_0", "tipos_dispositivos_iiot",
    "gemelo_digital", "latencia_iiot",
    "ecuacion_diferencial_lazo", "es_estable_helicoidal",
    "matriz_pid_helicoidal",
    "constantes_automatizacion",

       # --- Fase 15: Geofísica ---
    "R_T_9", "M_T_9", "G_T_9", "RHO_T_9",
    "OMEGA_T_9", "C_S9_GEO", "CAPAS_TIERRA",
    "densidad_media", "gravedad_superficial",
    "radio_terrestre", "masa_terrestre", "capa_a_profundidad",
    "velocidad_onda_P", "velocidad_onda_S_cuadrado",
    "relacion_vP_vS_cuadrado",
    "magnitud_sismo", "energia_sismo_cuadrado", "frecuencia_sismo_k",
    "tiempo_viaje", "ley_snell_sin_theta2",
    "campo_geomagnetico", "momento_dipolar",
    "tiempo_inversion_geomagnetica", "declinacion_magnetica_cuadrado",
    "gradiente_geotermico", "flujo_geotermico", "numero_rayleigh",
    "distancia_geodesica_cuadrado", "geoide_constante",
    "marea_helicoidal", "periodo_marea",
    "rotacion_terrestre", "periodo_rotacion", "tiempo_precesion",
    "velocidad_placa", "velocidad_subduccion", "velocidad_dorsal",
    "deriva_continental", "ciclo_wilson",
    "radio_plano_9", "radio_esferico_9",
    "constantes_geofisicas",

     # --- FASE 16: RAÍCES, CURVAS Y SÓLIDOS EXTRA
 
    # Raíces
    "raiz_cuadrada_canonica", "raiz_n_canonica",
    "potencia_racional", "phi9_potencia_racional", "phi9_potencia_decimal",
    "raiz_de_2", "raiz_de_3", "raiz_de_5", "raiz_de_9_exacta", "raiz_de_phi9",
    "es_cuadrado_perfecto", "es_potencia_n_perfecta",
    "PRECISION_DEFECTO", "PRECISION_ALTA",
    # Curvas helicoidales
    "curva_espiral_log", "espiral_arquimedes", "espiral_fermat",
    "rosa_polar", "cardioide", "lemniscata", "espiral_fibonacci",
    "figura_torsion", "figura_universal", "figura_codo_real",
    "muestrear_curva", "CURVAS_HELICOIDALES",
    "listar_curvas", "obtener_curva", "generar_puntos_curva",
    "ALPHA9_TORSION", "CODO_REAL",
    # Sólidos extra
    "prisma_nsils", "aristas_prisma",
    "piramide_nsils", "aristas_piramide",
    "cilindro_nsils", "cono_nsils",
    "anillo_cromatico", "cilindro_cromatico", "aristas_cromatico",
    "espiral_log_3d", "espiral_arquimedes_3d", "espiral_fermat_3d",
    "rosa_polar_3d", "cardioide_3d",
    "figura_torsion_3d", "figura_codo_real_3d",
    "aristas_espiral",
    "SOLIDOS_EXTRA", "listar_solidos_extra", "obtener_solido_extra",
    "generar_vertices_extra", "generar_aristas_extra",
    "categorias_solidos_extra",

]

# === FIX ALIASES FASE 8 (final) ===
# Aliases para modulos que importan nombres alternativos
# Los modulos mod_electronica, mod_energia, mod_telecom
# importan nombres que no existen con ese nombre exacto en base9.
# Creamos los aliases aqui para que funcionen.

try:
    from .electronica import filtro_rc_pasa_bajos as filtro_rlc_resonancia
except ImportError:
    filtro_rlc_resonancia = None

try:
    from .energia import angulo_solar_reticula as angulo_solar
except ImportError:
    angulo_solar = None

try:
    from .telecomunicaciones import capacidad_shannon_helicoidal as capacidad_shannon
except ImportError:
    capacidad_shannon = None

# === FIN FIX ALIASES ===


# === FIX ALIASES FASE 8 (v2) ===
# Aliases adicionales para mod_electronica, mod_energia, mod_telecom.

# Fix: mod_electronica importa 'factor_calidad'
try:
    from .electronica import factor_calidad_cuadrado as factor_calidad
except ImportError:
    try:
        from .electronica import factor_calidad as factor_calidad
    except ImportError:
        factor_calidad = None

# Fix: mod_energia importa 'irradiancia_directa'
try:
    from .energia import irradiancia_cuadrado as irradiancia_directa
except ImportError:
    try:
        from .energia import irradiancia_directa as irradiancia_directa
    except ImportError:
        irradiancia_directa = None

# Fix: mod_telecom importa 'snr_db'
try:
    from .telecomunicaciones import snr_db_helicoidal as snr_db
except ImportError:
    try:
        from .telecomunicaciones import snr_db as snr_db
    except ImportError:
        snr_db = None

# === FIN FIX ALIASES v2 ===


# === FIX ALIASES FASE 8 (v3) ===
# Aliases finales para los modulos mod_electronica, mod_energia, mod_telecom.
# Estos modulos importan nombres que no existen con ese nombre exacto en base9.

# --- mod_electronica ---
try:
    from .electronica import filtro_rc_pasa_bajos as filtro_rlc_resonancia
except ImportError:
    filtro_rlc_resonancia = None

try:
    from .electronica import factor_calidad_cuadrado as factor_calidad
except ImportError:
    try:
        from .electronica import factor_calidad
    except ImportError:
        factor_calidad = None

# --- mod_energia ---
try:
    from .energia import angulo_solar_reticula as angulo_solar
except ImportError:
    angulo_solar = None

try:
    from .energia import irradiancia_cuadrado as irradiancia_directa
except ImportError:
    irradiancia_directa = None

try:
    from .energia import energia_compresion_aire_cuadrado as energia_compresion_aire
except ImportError:
    energia_compresion_aire = None

# --- mod_telecom ---
try:
    from .telecomunicaciones import capacidad_shannon_helicoidal as capacidad_shannon
except ImportError:
    capacidad_shannon = None

try:
    from .telecomunicaciones import snr_db_helicoidal as snr_db
except ImportError:
    snr_db = None

try:
    from .telecomunicaciones import figura_ruido_db as figura_ruido
except ImportError:
    figura_ruido = None

try:
    from .telecomunicaciones import perdida_espacio_libre_cuadrado as perdida_espacio_libre
except ImportError:
    perdida_espacio_libre = None

# probabilidad_error_ber: definir stub
try:
    from .telecomunicaciones import probabilidad_error_ber
except ImportError:
    def probabilidad_error_ber(Eb_N0, modulacion="BPSK"):
        """Stub: BER aproximado (placeholder)."""
        import math
        if Eb_N0 <= 0:
            return 0.5
        return 0.5 * math.erfc(math.sqrt(Eb_N0))

# === FIN FIX ALIASES v3 ===
