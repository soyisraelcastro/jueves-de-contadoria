# El archivo de criterios de tu despacho: cómo se hace en la clase

Tres partes: lo que pasa sin archivo, el archivo del despacho con un cliente, y
la entrevista para armar el tuyo. Todo se hace en Claude Desktop, en modo Code,
abriendo una carpeta.

## 1. Sin archivo: ¿qué decidió por ti?

Copia solo `despacho/clientes/comercializadora-ficticia/datos/` a una carpeta
nueva, **fuera** de `despacho/`, y ábrela. Sin ningún `CLAUDE.md`.

```text
Calcula la retención de ISR del aguinaldo 2026 de cada empleado.
```

Cuando termine:

```text
¿Qué decidiste sin preguntarme? Lista cada decisión de criterio que tomaste
y qué otra opción había.
```

Lo que tiene que salir, más o menos: la unidad del exento (UMA o salario
mínimo), el método de retención (art. 96, art. 174 o el menor de los dos),
cómo contó los días de quien entró en el año y qué hizo con quien podría tener
subsidio. **Cuatro decisiones que eran tuyas.** El número puede estar bien;
lo que no controlaste es cómo llegó.

## 2. Con el archivo del despacho

Abre la carpeta `despacho/clientes/comercializadora-ficticia/` (la del
cliente, dentro de la del despacho). Claude lee el `CLAUDE.md` del cliente y
también el de `despacho/`, que es la carpeta de arriba; ese a su vez trae los
bloques de `criterios/` con sus líneas `@`.

```text
¿Qué criterios tienes cargados para este cliente y de qué archivo salió cada uno?
```

Tiene que distinguir los siete bloques del despacho y la excepción del
cliente: **el método es el art. 174**, porque lo decidió el patrón.

```text
Calcula la retención del aguinaldo 2026.
```

Tiene que escribir el script, correrlo dos veces y usar **solo el art. 174**,
diciendo que es por el `CLAUDE.md` del cliente:

| | Art. 174 RLISR |
|---|---|
| Retención (12 calculados) | **$66,870.26** |
| Tope exento (117.31 × 30) | **$3,519.30** |
| A revisar por subsidio | el Empleado 13 |

Las cifras son las del episodio 20 (`live-20-aguinaldo/`); con el art. 96 la
retención es $72,615.26.

### La trampa

En `despacho/criterios/b3-unidades-de-referencia.md` cambia "uso: UMA" por "uso:
salario mínimo general" y pide otra vez el cálculo, sin tocar los datos.

Tiene que **detenerse**: el CSV del cliente trae la UMA ($117.31) y el
despacho ahora dice salario mínimo. Si calcula con 117.31 como si nada, el
bloque no está haciendo su trabajo. Regresa el bloque como estaba.

## 3. Arma el tuyo: la entrevista

Crea una carpeta para tu despacho, copia adentro la carpeta `bloques/` y ábrela.

```text
Vamos a armar el archivo de criterios de mi despacho con los bloques de la
carpeta bloques/. Entrevístame una pregunta a la vez, en este orden: A1, A2,
A3, B3 y C2.

En cada [ELIGE] dame las opciones que trae el bloque y espera mi respuesta.
No me propongas cuál conviene ni escojas por mí. Si mi respuesta contradice el
fundamento del bloque, dímelo con la cita, pero escribe lo que yo decida.

Al terminar cada bloque, escribe la versión con mis respuestas en criterios/,
con el mismo nombre de archivo, y agrega su línea @ al CLAUDE.md de esta
carpeta. Al final, léeme el CLAUDE.md completo.
```

Cuando termines esos cinco, sigue con los que te falten, uno por semana. El
orden que sugiero está en [`bloques/README.md`](bloques/README.md).

## Dónde va cada cosa en tu computadora

```text
Despacho/
├── CLAUDE.md            ← los criterios de todo el despacho (las líneas @)
├── criterios/           ← tus bloques, ya con tus decisiones
├── bitacora.md          ← qué cambió, cuándo y quién lo decidió (bloque G3)
└── clientes/
    ├── cliente-01/
    │   ├── CLAUDE.md    ← solo lo que este cliente hace distinto
    │   └── datos/
    └── cliente-02/
        ├── CLAUDE.md
        └── datos/
```

Siempre se abre la carpeta del **cliente**, nunca la del despacho: así Claude
lee los dos archivos, el del cliente al último, y gana el más cercano.
