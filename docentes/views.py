from django.shortcuts import render

def rendimiento(request):
    alumno = {
        'nombre': 'ORTIZ RAMON SAILIN JUNUE',
        'tema': 'Origen de la vida',
        'evaluaciones': {
            'Evaluación diagnóstica': 60,
            'Actividades prácticas': 85,
            'Evaluación final': 78,
        },
        'objetivo': 'Explicar las principales teorías sobre el origen de la vida',
        'estado': 'En proceso de consolidación',
        'subtemas': {
            'Abiogénesis': 60,
            'Panspermia': 50,
            'Evolución química': 70,
        }
    }
    return render(request, 'docentes/rendimiento.html', {'alumno': alumno})

def lista_estudiantes(request):
    estudiantes = [
        {
            'nombre': "AMBULUDI LOZANO FERNANDO ALESKY",
            'calificaciones': {
                'Operaciones con radicales': 8,
                'Horas de estudio': 3,
                'Intervalos': 7,
                'Operaciones con polinomios': 8,
                'Factorización': 9,
            }
        },
        {
            'nombre': "CABRERA PIEDRA CRISTHIAN YANDEL",
            'calificaciones': {
                'Operaciones con radicales': 7,
                'Notación Científica': 8,
                'Intervalos': 6,
                'Operaciones con polinomios': 8,
                'Factorización': 7,
            }
        },
        {
            'nombre': "CANGO SACA SAMMY PAKARINA",
            'calificaciones': {
                'Operaciones con radicales': 8,
                'Notación Científica': 9,
                'Intervalos': 7,
                'Operaciones con polinomios': 6,
                'Factorización': 10,
            }
        },
        {
            'nombre': "ESPINOZA CORONEL AARON ISAI",
            'calificaciones': {
                'Operaciones con radicales': 5,
                'Notación Científica': 6,
                'Intervalos': 5,
                'Operaciones con polinomios': 6,
                'Factorización': 6,
            }
        },
    ]

    materias = ['Operaciones con radicales', 'Notación Científica', 'Intervalos', 'Operaciones con polinomios', 'Factorización']

    context = {
        'estudiantes': estudiantes,
        'materias': materias,
    }
    return render(request, 'docentes/lista_estudiantes.html', context)

def progreso(request):
    alumno = {
        'nombre': 'JARAMILLO ORDOÑEZ JOSTIN VALENTINO',
        'tema': 'Origen de la vida',
        'avance_porcentaje': 75,
        'subtemas_completados': {
            'Teoría de la generación espontánea': True,
            'Experimento de Miller-Urey': True,
            'Teoría de la panspermia': False,
        },
        'tiempo_estudio': '2h 10min',
        'ultima_interaccion': 'hace 1 día',
    }
    return render(request, 'docentes/progreso.html', {'alumno': alumno})

def retroalimentacion(request):
    recomendaciones = {
        'nombre': 'JAPON GUAILLAS YANDRY AMAUTA',
        'enfoque': 'Biología – Urgente: Riesgo de bajo rendimiento',
        'diagnostico': {
            'promedio': 6.0,
            'tendencia': 'baja',
            'temas_criticos': {
                'Macromoléculas': 6.0,
                'Origen de la vida': 5.0,
            },
            'causas': [
                'Dificultad para conectar conceptos teóricos con aplicaciones prácticas.',
                'Falta de técnicas de estudio efectivas.',
                'Posible desmotivación o ansiedad.',
            ],
        },
        'plan_accion': {
            'temas_criticos': {
                'Origen de la vida': {
                    'nota': 5.0,
                    'acciones': [
                        'Visualiza el proceso con diagramas de flujo.',
                        'Resuelve preguntas de comparación.',
                        'Busca videos educativos (ej. Amoeba Sisters).',
                    ],
                    'recursos': [
                        'Libro: "El origen de la vida" de Alexander Oparín.',
                        'Khan Academy - Biología → Origen de la vida.',
                    ],
                },
                'Macromoléculas': {
                    'nota': 6.0,
                    'acciones': [
                        'Crea mapas mentales y nemotecnias.',
                        'Analiza etiquetas de alimentos.',
                    ],
                    'recursos': [
                        'Juego interactivo "Macromoléculas: Construye una célula".',
                        'Flashcards en Anki o Quizlet.',
                    ],
                },
            },
            'estrategias_generales': [
                'Estudio activo: explica en voz alta y haz resúmenes.',
                'Técnica Pomodoro para sesiones de estudio.',
                'Exámenes simulados y revisión de errores.',
                'Tutorías y apoyo externo.',
                'Metas pequeñas y recompensas.',
            ],
            'alertas_seguimiento': [
                'Si no mejora en próximos exámenes, considera apoyo psicológico.',
                'No perder más de 2 clases seguidas.',
                'Autoevaluación semanal recomendada.',
            ],
            'recursos_adicionales': [
                'Apps: PhET Interactive Simulations, Socratic.',
                'YouTube: Kurzgesagt, Bozeman Science.',
                'Libros: "Biología" de Campbell, "El gen egoísta".',
            ],
            'mensaje_final': 'Tu situación es recuperable, requiere acción inmediata y disciplinada.',
        },
        'acciones_iniciales': [
            'Revisar "Origen de la vida" con videos y diagramas.',
            'Hacer resumen de macromoléculas usando nemotecnias.',
            'Buscar un compañero para estudiar esta semana.',
        ],
    }
    return render(request, 'docentes/retroalimentacion.html', {'recomendaciones': recomendaciones})

def seguimiento(request):
    curso = {
        'nombre': '1° BGU - Materia: Biología',
        'promedio_general': 74.2,
        'estudiantes_bajo_rendimiento': 5,
        'estudiantes_progreso_completo': '20 de 28',
        'alertas': [
            {'nombre': 'PUCHAICELA ZHUNAULA DEYSI LISBETH', 'alerta': 'sin actividad en el tema desde hace 8 días'},
            {'nombre': 'PEREZ CABRERA MATEO ALEXANDER', 'alerta': 'rendimiento bajo en “Teoría de la evolución química” (52%)'},
        ],
    }
    return render(request, 'docentes/seguimiento.html', {'curso': curso})