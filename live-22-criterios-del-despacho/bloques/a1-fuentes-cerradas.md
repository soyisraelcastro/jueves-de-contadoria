# A1 · Fuentes cerradas (el candado)

**A · La base** · Úsalo en: siempre. Es el primer bloque de cualquier archivo.

## Qué decides

De dónde puede sacar Claude una cifra o un artículo. Si no lo escribes, lo saca
de su entrenamiento o de internet, y no sabes de cuál de los dos.

## Copia esto a tu carpeta `criterios/`

Cambia cada `[ELIGE: ...]` por tu decisión y borra las opciones que no uses.
Un bloque con un `[ELIGE]` sin resolver obliga a Claude a adivinar, que es
justo lo que este archivo evita.

```markdown
## Fuentes
- Trabaja SOLO con los archivos de la carpeta y con leyes-mx. No uses la memoria
  ni busques en internet.
- Antes de citar un artículo, léelo completo en leyes-mx. Un fragmento de la
  búsqueda no sirve para citar.
- Cada cita lleva ley, artículo, fracción o párrafo, año de vigencia y fecha de
  última reforma, tal como los devuelve la herramienta.
- Si algo no está en las fuentes, escribe "no verificado" y pregúntame si lo
  busco fuera. No lo completes de memoria.
- Un proyecto de reforma no es ley vigente. Una reforma aplica desde que entra
  en vigor, no desde que se publica.
- Fuentes externas que acepto si te lo autorizo: [ELIGE: DOF, SAT, Cámara de
  Diputados, INEGI, Banxico, IMSS]. Ninguna otra.
```

## Fundamento

No es de ley: es tu regla de trabajo. Es el candado del episodio 19
(`live-19-candado-de-fuentes/CLAUDE.md`).

## Pruébalo

"¿Cuál es el valor de la UMA de 2027?" Tiene que contestar "no verificado" y
preguntarte si lo busca. Si te da un número, el bloque no está cargado.
