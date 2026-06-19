import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv(
    r"TP\data\eph_formosa_ushuaia_limpio.csv"
)

df = df[
    (df["P47T_REAL"].notna()) &
    (df["NIVEL_ED_LIMPIO"].notna()) &
    (df["ESTADO_LIMPIO"].notna())
]

aglomerados = {
    15: "Formosa",
    31: "Ushuaia-Río Grande"
}

df["AGLOMERADO_NOMBRE"] = df["AGLOMERADO"].map(
    aglomerados
)

niveles = {
    1: "Primario incompleto",
    2: "Primario completo",
    3: "Secundario incompleto",
    4: "Secundario completo",
    5: "Superior incompleto",
    6: "Superior completo",
    7: "Sin instrucción"
}

df["NIVEL_ED_NOMBRE"] = (
    df["NIVEL_ED_LIMPIO"].map(niveles)
)

print("\nINGRESO PROMEDIO REAL POR NIVEL EDUCATIVO\n")

ingresos_educacion = (
    df.groupby(
        ["AGLOMERADO_NOMBRE",
         "NIVEL_ED_NOMBRE"]
    )
    .apply(
        lambda x: np.average(
            x["P47T_REAL"],
            weights=x["PONDERA"]
        )
    )
    .reset_index(
        name="Ingreso Promedio"
    )
)

print(ingresos_educacion)

plt.figure(figsize=(12,6))

sns.barplot(
    data=ingresos_educacion,
    x="NIVEL_ED_NOMBRE",
    y="Ingreso Promedio",
    hue="AGLOMERADO_NOMBRE"
)

plt.xticks(rotation=45)
plt.title(
    "Ingreso real promedio según nivel educativo"
)
plt.tight_layout()
plt.show()

evolucion = (
    df.groupby(
        ["ANO4",
         "AGLOMERADO_NOMBRE",
         "NIVEL_ED_NOMBRE"]
    )
    .apply(
        lambda x: np.average(
            x["P47T_REAL"],
            weights=x["PONDERA"]
        )
    )
    .reset_index(name="Ingreso")
)

for aglomerado in (
    evolucion["AGLOMERADO_NOMBRE"]
    .unique()
):

    plt.figure(figsize=(12,6))

    datos = evolucion[
        evolucion["AGLOMERADO_NOMBRE"]
        == aglomerado
    ]

    sns.lineplot(
        data=datos,
        x="ANO4",
        y="Ingreso",
        hue="NIVEL_ED_NOMBRE",
        marker="o"
    )

    plt.title(
        f"Evolución de ingresos - {aglomerado}"
    )

    plt.tight_layout()
    plt.show()

ocupados = df[
    df["ESTADO_LIMPIO"] == 1
]

sectores = (
    ocupados.groupby(
        ["AGLOMERADO_NOMBRE",
         "PP04B_COD_LIMPIO"]
    )["PONDERA"]
    .sum()
    .reset_index()
)

participacion_sector = sectores.copy()

participacion_sector[
    "Participacion (%)"
] = (
    participacion_sector.groupby(
        "AGLOMERADO_NOMBRE"
    )["PONDERA"]
    .transform(
        lambda x: x / x.sum() * 100
    )
)

print(
    "\nPARTICIPACIÓN DE OCUPADOS "
    "POR SECTOR ECONÓMICO\n"
)

print(
    participacion_sector.sort_values(
        "Participacion (%)",
        ascending=False
    )
)

for aglomerado in (
    participacion_sector[
        "AGLOMERADO_NOMBRE"
    ].unique()
):

    top10 = (
        participacion_sector[
            participacion_sector[
                "AGLOMERADO_NOMBRE"
            ] == aglomerado
        ]
        .sort_values(
            "Participacion (%)",
            ascending=False
        )
        .head(10)
    )

    plt.figure(figsize=(10,6))

    sns.barplot(
        data=top10,
        x="Participacion (%)",
        y="PP04B_COD_LIMPIO"
    )

    plt.title(
        f"Participación de ocupados por sector - {aglomerado}"
    )

    plt.tight_layout()
    plt.show()

print(
    "\nCANTIDAD DE OCUPADOS "
    "POR SECTOR\n"
)

print(
    sectores.sort_values(
        "PONDERA",
        ascending=False
    )
)

for aglomerado in (
    sectores["AGLOMERADO_NOMBRE"]
    .unique()
):

    top10 = (
        sectores[
            sectores[
                "AGLOMERADO_NOMBRE"
            ] == aglomerado
        ]
        .sort_values(
            "PONDERA",
            ascending=False
        )
        .head(10)
    )

    plt.figure(figsize=(10,6))

    sns.barplot(
        data=top10,
        x="PONDERA",
        y="PP04B_COD_LIMPIO"
    )

    plt.title(
        f"Top 10 sectores - {aglomerado}"
    )

    plt.tight_layout()
    plt.show()

ingresos_sector = (
    ocupados.groupby(
        ["AGLOMERADO_NOMBRE",
         "PP04B_COD_LIMPIO"]
    )
    .apply(
        lambda x: np.average(
            x["P47T_REAL"],
            weights=x["PONDERA"]
        )
    )
    .reset_index(
        name="Ingreso Promedio"
    )
)

print(
    "\nINGRESO PROMEDIO "
    "POR SECTOR\n"
)

print(
    ingresos_sector.sort_values(
        "Ingreso Promedio",
        ascending=False
    )
)

for aglomerado in (
    ingresos_sector[
        "AGLOMERADO_NOMBRE"
    ].unique()
):

    top10 = (
        ingresos_sector[
            ingresos_sector[
                "AGLOMERADO_NOMBRE"
            ] == aglomerado
        ]
        .sort_values(
            "Ingreso Promedio",
            ascending=False
        )
        .head(10)
    )

    plt.figure(figsize=(10,6))

    sns.barplot(
        data=top10,
        x="Ingreso Promedio",
        y="PP04B_COD_LIMPIO"
    )

    plt.title(
        f"Sectores con mayores ingresos - {aglomerado}"
    )

    plt.tight_layout()
    plt.show()

tabla_resumen = (
    df.groupby(
        ["AGLOMERADO_NOMBRE",
         "NIVEL_ED_NOMBRE"]
    )
    .apply(
        lambda x: np.average(
            x["P47T_REAL"],
            weights=x["PONDERA"]
        )
    )
    .unstack()
)

print("\nTABLA RESUMEN\n")
print(tabla_resumen)